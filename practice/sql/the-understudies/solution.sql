WITH cte AS (
  SELECT
    department,
    salary,
    dense_RANK() OVER (
      PARTITION BY department
      ORDER BY salary DESC
    ) AS rnk
  FROM employees
)

SELECT
  distinct department, salary as fifth_highest_salary
FROM cte
WHERE rnk = 5
