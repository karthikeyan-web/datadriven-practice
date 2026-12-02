WITH cte AS(SELECT user_id,  SUM(total_amount) AS total_spend,  COUNT(transaction_id) AS txn_count,  round(AVG(total_amount),2) AS avg_txn_size

FROM transactions
GROUP BY user_id
having count(transaction_id) > 12
ORDER BY avg_txn_size DESC)



SELECT  *
FROM cte
