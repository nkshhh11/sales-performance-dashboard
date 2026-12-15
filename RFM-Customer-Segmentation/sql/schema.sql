CREATE TABLE IF NOT EXISTS transactions (
 OrderID TEXT NOT NULL, CustomerID TEXT NOT NULL, OrderDate TEXT NOT NULL,
 Quantity INTEGER NOT NULL, UnitPrice REAL NOT NULL, Status TEXT NOT NULL, Revenue REAL
);
CREATE VIEW IF NOT EXISTS customer_rfm AS
SELECT CustomerID,
 CAST(julianday((SELECT MAX(OrderDate) FROM transactions), MAX(OrderDate)) AS INTEGER) AS Recency,
 COUNT(DISTINCT OrderID) AS Frequency,
 SUM(COALESCE(Revenue, Quantity * UnitPrice)) AS Monetary
FROM transactions
WHERE Status <> 'Cancelled' AND Quantity > 0 AND UnitPrice > 0
GROUP BY CustomerID;
