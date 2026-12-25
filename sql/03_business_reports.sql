-- 1. Daily transaction volume and value
SELECT transaction_date,
       COUNT(*) AS transaction_count,
       ROUND(SUM(amount), 2) AS total_amount
FROM transactions
GROUP BY transaction_date
ORDER BY transaction_date;

-- 2. Monthly debit and credit summary
SELECT substr(transaction_date, 1, 7) AS month,
       transaction_type,
       COUNT(*) AS transaction_count,
       ROUND(SUM(amount), 2) AS total_amount
FROM transactions
WHERE status = 'SUCCESS'
GROUP BY substr(transaction_date, 1, 7), transaction_type
ORDER BY month, transaction_type;

-- 3. Channel performance
SELECT channel,
       COUNT(*) AS total_transactions,
       SUM(CASE WHEN status = 'SUCCESS' THEN 1 ELSE 0 END) AS successful,
       SUM(CASE WHEN status = 'FAILED' THEN 1 ELSE 0 END) AS failed,
       ROUND(100.0 * SUM(CASE WHEN status = 'SUCCESS' THEN 1 ELSE 0 END)
             / COUNT(*), 2) AS success_rate_pct
FROM transactions
GROUP BY channel
ORDER BY total_transactions DESC;

-- 4. Branch-wise transaction value
SELECT branch,
       COUNT(*) AS transaction_count,
       ROUND(SUM(amount), 2) AS total_amount
FROM transactions
WHERE status = 'SUCCESS'
GROUP BY branch
ORDER BY total_amount DESC;

-- 5. Customers with more than one failed transaction
SELECT customer_id, COUNT(*) AS failed_count
FROM transactions
WHERE status = 'FAILED'
GROUP BY customer_id
HAVING COUNT(*) > 1;
