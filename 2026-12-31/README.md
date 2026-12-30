# 31 December 2026

| Topic | Program | Run it |
| --- | --- | --- |
| Cloud data | Shows how the auto-suspend setting changes a Snowflake warehouse bill | `python cloud-data/warehouse_bill.py` |

Edit `every(minutes=15, seconds=20)` in the file to match your own workload.

## Limits

This models the billing rule in plain Python and has not been compared with a real Snowflake bill. It ignores the cache you lose when a warehouse stops, multi-cluster warehouses, storage and cloud services charges, and any delay before a warehouse suspends. Credits per hour are for Gen1 standard warehouses.

## Sources

Snowflake documentation: [compute cost](https://docs.snowflake.com/en/user-guide/cost-understanding-compute), [warehouse considerations](https://docs.snowflake.com/en/user-guide/warehouses-considerations), [warehouse sizes](https://docs.snowflake.com/en/user-guide/warehouses-overview)
