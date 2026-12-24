from odoo.upgrade import util


def migrate(cr, version):
    # odoo/odoo#312396: add the new withholding taxes, accounts and fiscal position to the
    # companies already on the Panamanian chart, and the withholding tax base account
    # they need.
    env = util.env(cr)
    ChartTemplate = env["account.chart.template"]
    for company in env["res.company"].search([("chart_template", "=", "pa")], order="parent_path"):
        ChartTemplate.try_loading("pa", company)
        if not company.withholding_tax_base_account_id:
            company.withholding_tax_base_account_id = ChartTemplate.with_company(company).ref(
                "1_1_05_04", raise_if_not_found=False
            )
