# 3 January 2027

- `cloud-data/who_scanned_most.sql`: finds who scanned the most data in Amazon Athena, using its `query_executions` system table. Column names come from the [AWS documentation](https://docs.aws.amazon.com/athena/latest/ug/athena-system-table-query-executions.html). Not run on Athena yet.
- `cloud-data/try_locally.py`: runs the same query on made-up data with DuckDB. Needs `pip install duckdb`.

The quantum, generative AI and cybersecurity programs are in [2 January](../2027-01-02/).
