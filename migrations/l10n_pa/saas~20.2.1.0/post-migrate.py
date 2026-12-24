from odoo.upgrade import util

# odoo/odoo#312395: corregimientos left behind in their former district when Almirante,
# Mariato, Jirondai and Santa Catalina o Calovébora were split off, mapped to the record
# of the district they belong to now. The former ones are no longer in the data file, so
# they are removed at the end of the update.
REPLACED_CORREGIMIENTOS = {
    "correg_pa_1_2_5": "correg_pa_1_4_6",  # Valle de Risco
    "correg_pa_9_6_2": "correg_pa_9_12_2",  # Arenas
    "correg_pa_9_6_9": "correg_pa_9_12_5",  # Tebario
    "correg_pa_12_6_2": "correg_pa_12_8_2",  # Buri
    "correg_pa_12_6_3": "correg_pa_12_8_3",  # Guariviara
    "correg_pa_12_6_8": "correg_pa_12_8_5",  # Tuwai
    "correg_pa_12_6_9": "correg_pa_12_8_4",  # Man Creek
    "correg_pa_12_7_3": "correg_pa_12_9_1",  # Santa Catalina o Calovébora
    "correg_pa_12_7_4": "correg_pa_12_9_3",  # Loma Yuca
    "correg_pa_12_7_7": "correg_pa_12_9_5",  # Valle Bonito
}


def migrate(cr, version):
    # Keep what references a removed corregimiento (partners...) on its replacement,
    # instead of losing it when the record is deleted. The xmlids stay on the old
    # records, so that they are still removed at the end of the update.
    id_mapping = {}
    for old_xmlid, new_xmlid in REPLACED_CORREGIMIENTOS.items():
        old_id = util.ref(cr, "l10n_pa." + old_xmlid)
        new_id = util.ref(cr, "l10n_pa." + new_xmlid)
        if old_id and new_id:
            id_mapping[old_id] = new_id
    if id_mapping:
        util.replace_record_references_batch(
            cr, id_mapping, "l10n_pa.res.city.corregimiento", replace_xmlid=False
        )

    # Corregimientos now belong to a new district (e.g. Volcán, from Bugaba to Tierras
    # Altas): align the district of their partners.
    util.explode_execute(
        cr,
        """
        UPDATE res_partner p
           SET city_id = c.city_id
          FROM l10n_pa_res_city_corregimiento c
          JOIN ir_model_data imd
            ON imd.module = 'l10n_pa'
           AND imd.model = 'l10n_pa.res.city.corregimiento'
           AND imd.res_id = c.id
         WHERE p.l10n_pa_corregimiento = c.id
           AND p.city_id IS DISTINCT FROM c.city_id
           AND {parallel_filter}
        """,
        table="res_partner",
        alias="p",
    )

    # Districts were renamed (e.g. Arraijan -> Arraiján) or changed: the city name of
    # their partners follows them.
    util.explode_execute(
        cr,
        """
        UPDATE res_partner p
           SET city = city.name->>'en_US'
          FROM res_city city
          JOIN ir_model_data imd
            ON imd.module = 'l10n_pa'
           AND imd.model = 'res.city'
           AND imd.res_id = city.id
         WHERE p.city_id = city.id
           AND p.city IS DISTINCT FROM city.name->>'en_US'
           AND {parallel_filter}
        """,
        table="res_partner",
        alias="p",
    )
