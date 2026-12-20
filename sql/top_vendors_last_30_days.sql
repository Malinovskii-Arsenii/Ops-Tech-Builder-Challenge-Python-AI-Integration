SELECT
    vendor,
    SUM(amount) AS total_amount
FROM
    invoices
WHERE
    created_at >= NOW() - INTERVAL '30 days'
GROUP BY
    vendor
ORDER BY
    total_amount DESC
LIMIT 5;
