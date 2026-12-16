-- Run these in pgAdmin (Query Tool). Select one query and press F5.

-- 1) Model performance
SELECT * FROM model_results ORDER BY id DESC;

-- 2) Top 20 customers most likely to leave
SELECT p.customer_id, p.probability, c.contract, c.tenure, c.monthly_charges, c.has_left AS actually_left
FROM predictions p
JOIN customers c USING (customer_id)
ORDER BY p.probability DESC
LIMIT 20;

-- 3) How many customers are predicted to leave
SELECT predicted_left, COUNT(*) FROM predictions GROUP BY predicted_left;

-- 4) Average risk by contract type
SELECT c.contract, ROUND(AVG(p.probability), 3) AS avg_probability
FROM predictions p
JOIN customers c USING (customer_id)
GROUP BY c.contract
ORDER BY avg_probability DESC;
