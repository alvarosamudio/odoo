# Upgrade scripts for l10n_pa (odoo/upgrade)

Upgrade scripts for the `l10n_pa` PRs, moved out of the module as requested in the
review of odoo/odoo#312395. They are written for odoo/upgrade, using `upgrade-util`.
Cherry-pick them into that repository.

| File | PR | What it does |
|---|---|---|
| `migrations/l10n_pa/saas~20.2.1.0/pre-migrate.py` | #312395 | Gives the module's districts and corregimientos a placeholder code before the data is reloaded, as DGI codes move from one record to another (unique constraints). |
| `migrations/l10n_pa/saas~20.2.1.0/post-migrate.py` | #312395 | Moves the references to the 10 removed corregimientos to their replacement (`replace_record_references_batch`), then aligns the district and city name of the partners (`explode_execute`). |
| `migrations/base/saas~20.2.1.3/pre-l10n_pa.py` | #312396 | Declares the new dependency `l10n_pa` -> `l10n_account_withholding_tax` (`new_module_dep`). |
| `migrations/l10n_pa/saas~20.2.1.0/end-withholding-taxes.py` | #312396 | Loads the new withholding taxes, accounts and fiscal position on the companies using the `pa` chart, and sets their withholding tax base account. |

Assumptions to check when picking them:

- The version folders target master (`saas~20.2`), with `l10n_pa` at its default
  version 1.0 (the manifest bump was dropped from the PRs) and `base` at 1.3. Rename
  them if the PRs land in a later series.
- `replace_xmlid=False` keeps the xmlids on the removed corregimientos, so the ORM
  still deletes them at the end of the update, as they are no longer in the data file.
- The scripts of #312396 are only needed once that PR is merged, and can be picked
  separately from those of #312395.
