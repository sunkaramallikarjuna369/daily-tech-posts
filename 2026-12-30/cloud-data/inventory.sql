-- Run on a schedule and save the result as a CSV outside the catalog.
-- Replace my_catalog. Column names follow the Databricks information_schema.
SELECT table_type AS kind, concat_ws('.', table_catalog, table_schema, table_name) AS name
FROM my_catalog.information_schema.tables WHERE table_schema <> 'information_schema'
UNION ALL
SELECT 'VOLUME', concat_ws('.', volume_catalog, volume_schema, volume_name)
FROM my_catalog.information_schema.volumes
UNION ALL
SELECT 'FUNCTION', concat_ws('.', routine_catalog, routine_schema, routine_name)
FROM my_catalog.information_schema.routines WHERE routine_schema <> 'information_schema';

-- Views cannot be undropped, so keep their definitions too.
SELECT table_schema, table_name, view_definition FROM my_catalog.information_schema.views;
