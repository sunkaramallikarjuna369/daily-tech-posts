# 30 December 2026

## cloud-data: a recovery plan for a dropped Databricks catalog

`UNDROP CATALOG` and `UNDROP SCHEMA` became generally available on 3 December 2026
(Databricks SQL and Databricks Runtime 19 and above). They restore the container only.

    python cloud-data/undrop_plan.py cloud-data/sample_inventory.csv

This prints the UNDROP statements in order: catalogs, schemas, then tables and volumes.
It lists views, functions and other types separately, because views, functions and models
cannot be undropped.

`undrop_plan.py` was run locally on the sample file. The SQL it prints, and
`inventory.sql`, have **not** been run on a Databricks workspace. Try them on a test catalog first.

Limits to know: the recovery window is 7 days by default, and recovery is not guaranteed.

Sources: [December 2026 release notes](https://docs.databricks.com/aws/en/release-notes/product/2026/december),
[UNDROP CATALOG](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-undrop-catalog),
[object lifecycle](https://docs.databricks.com/aws/en/data-governance/unity-catalog/object-storage-lifecycle)
