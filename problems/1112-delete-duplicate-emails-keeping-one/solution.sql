-- your query
SELECT id, email
FROM person
WHERE id IN (
    SELECT MIN(id)
    FROM person
    GROUP BY email
)
ORDER BY id ASC;