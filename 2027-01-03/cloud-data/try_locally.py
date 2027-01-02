"""Run who_scanned_most.sql on made-up data, without an AWS account.

    pip install duckdb
    python try_locally.py

It swaps the AWS table name for a small local table with the same column names.
The SQL has been run here on DuckDB only, not on Athena.
"""
from pathlib import Path

import duckdb

GB = 1024**3
ROWS = [  # person, GB scanned, hours ago
    ("asha", 2, 5), ("asha", 3, 30), ("asha", 1, 50),
    ("ravi", 410, 8),
    ("nightly-job", 12, 3), ("nightly-job", 12, 27), ("nightly-job", 12, 51),
    ("old-report", 900, 24 * 20),  # outside the 7 days
]
AWS_TABLE = '"s3tablescatalog/aws-athena"."metadata"."query_executions"'


def run():
    con = duckdb.connect()
    con.execute(
        "CREATE TABLE q (principal_arn VARCHAR, data_scanned_size BIGINT, submission_date_time TIMESTAMPTZ)"
    )
    for who, gb, hours in ROWS:
        con.execute(f"INSERT INTO q VALUES (?, ?, CURRENT_TIMESTAMP - INTERVAL {hours} HOUR)", [who, gb * GB])
    sql = Path(__file__).with_name("who_scanned_most.sql").read_text()
    assert AWS_TABLE in sql
    return con.execute(sql.replace(AWS_TABLE, "q")).fetchall()


if __name__ == "__main__":
    result = run()
    for who, queries, gb in result:
        print(f"{who:<12} {queries} queries  {gb:>7} GB")
    assert [r[0] for r in result] == ["ravi", "nightly-job", "asha"]
