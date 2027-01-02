-- Amazon Athena: which people scanned the most data in the last 7 days?
-- Needs Athena system tables turned on (Administration > System tables).
-- Only queries run after you turn it on are recorded.
SELECT
    principal_arn,
    COUNT(*) AS queries,
    ROUND(SUM(data_scanned_size) / POWER(1024.0, 3), 1) AS gb_scanned
FROM "s3tablescatalog/aws-athena"."metadata"."query_executions"
WHERE submission_date_time >= CURRENT_TIMESTAMP - INTERVAL '7' DAY
GROUP BY principal_arn
ORDER BY gb_scanned DESC
LIMIT 10
