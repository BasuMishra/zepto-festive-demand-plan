-- (a)
SELECT * FROM skus WHERE category='Pooja & Decor';
-- (b)
SELECT DISTINCT category FROM skus;
-- (c)
SELECT * FROM skus ORDER BY unit_price_inr DESC LIMIT 3;
-- (d)
SELECT * FROM skus WHERE category IN ('Sweets & Mithai','Pooja & Decor');
-- (e)
SELECT * FROM skus WHERE unit_price_inr BETWEEN 100 AND 300;
-- (f)
SELECT * FROM skus WHERE sku_name LIKE '%Box%';
-- (g)
SELECT * FROM skus WHERE lead_time_days IS NULL;
-- (h)
SELECT sku_name, unit_price_inr, ROUND(unit_price_inr * 0.18,2) AS tax_amount FROM skus;
