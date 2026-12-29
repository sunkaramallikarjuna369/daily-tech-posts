"""Print the Databricks SQL that brings back a dropped catalog, in the right order.

UNDROP CATALOG and UNDROP SCHEMA restore only the container. Tables and volumes
need their own UNDROP, and views, functions and models cannot be undropped.

Usage: python undrop_plan.py inventory.csv
The CSV has two columns, kind and name (catalog.schema.object). Save it BEFORE
anything goes wrong; inventory.sql shows how. This script only prints SQL. It
never connects to a workspace.
"""
import csv
import sys

UNDROP = {"MANAGED": "TABLE", "EXTERNAL": "TABLE", "VOLUME": "VOLUME"}


def quote(name):
    return ".".join(f"`{part}`" for part in name.split("."))


def plan(rows):
    catalogs, schemas, objects, manual = [], [], [], []
    for row in rows:
        kind, name = row["kind"].strip().upper(), row["name"].strip()
        parts = name.split(".")
        if len(parts) != 3:
            raise ValueError(f"expected catalog.schema.object, got: {name}")
        catalog, schema = parts[0], ".".join(parts[:2])
        if catalog not in catalogs:
            catalogs.append(catalog)
        if schema not in schemas:
            schemas.append(schema)
        if kind in UNDROP:
            objects.append(f"UNDROP {UNDROP[kind]} {quote(name)};")
        else:
            manual.append(f"--   {kind}: {name}")
    lines = ["-- 1. Catalogs"] + [f"UNDROP CATALOG {quote(c)};" for c in catalogs]
    lines += ["-- 2. Schemas"] + [f"UNDROP SCHEMA {quote(s)};" for s in schemas]
    lines += ["-- 3. Tables and volumes"] + objects
    if manual:
        lines += ["-- 4. Not covered above. Recreate views, functions and models from",
                  "--    source control. Check the docs for any other type."] + manual
    return "\n".join(lines)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python undrop_plan.py inventory.csv")
    with open(sys.argv[1], newline="", encoding="utf-8-sig") as f:
        print(plan(csv.DictReader(f)))
