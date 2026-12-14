Source: synthetic, written for this skill by the author.
SELECT region, COUNT(*) AS orders FROM orders WHERE status = 'shipped' GROUP BY region HAVING COUNT(*) > 10 ORDER BY orders DESC;
