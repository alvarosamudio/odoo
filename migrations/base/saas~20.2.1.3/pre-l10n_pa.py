from odoo.upgrade import util


def migrate(cr, version):
    # odoo/odoo#312396: the withholdings on payment of l10n_pa need l10n_account_withholding_tax
    util.new_module_dep(cr, "l10n_pa", "l10n_account_withholding_tax")
