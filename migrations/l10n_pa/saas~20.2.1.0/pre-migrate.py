def migrate(cr, version):
    # odoo/odoo#312395: the DGI division adds districts and renumbers some districts and
    # corregimientos, so a DGI code can move from one record to another (e.g. Capira
    # 13-2 -> 13-3 while Chame still holds 13-3). Give the records of the module a unique
    # placeholder code first, so the data files can reassign the codes without hitting
    # the unique constraints on the way. Records created by users are left alone.
    cr.execute(
        """
        UPDATE res_city c
           SET l10n_pa_code = 'tmp-' || c.id
          FROM ir_model_data imd
         WHERE imd.module = 'l10n_pa'
           AND imd.model = 'res.city'
           AND imd.res_id = c.id
        """
    )
    cr.execute(
        """
        UPDATE l10n_pa_res_city_corregimiento c
           SET l10n_pa_code = 'tmp-' || c.id
          FROM ir_model_data imd
         WHERE imd.module = 'l10n_pa'
           AND imd.model = 'l10n_pa.res.city.corregimiento'
           AND imd.res_id = c.id
        """
    )
