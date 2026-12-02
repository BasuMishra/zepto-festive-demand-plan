-- (a)
SELECT category,SUM(units_sold) AS total_units,SUM(stockout_days) AS total_stockout_days FROM weekly_sales JOIN skus USING(sku_id) GROUP BY category HAVING SUM(units_sold)>300000 ORDER BY total_units DESC;
-- (b)
SELECT s.sku_id,s.sku_name,COUNT(ws.week_no) AS sku_weeks FROM skus s LEFT JOIN weekly_sales ws USING(sku_id) GROUP BY s.sku_id ORDER BY sku_weeks,s.sku_id;
-- (c)
WITH totals AS (SELECT c.season, COUNT(*) AS total FROM weekly_sales w JOIN calendar_weeks c USING(week_no) GROUP BY c.season), affected AS (SELECT c.season, SUM(CASE WHEN stockout_days>0 THEN 1 ELSE 0 END) AS affected FROM weekly_sales w JOIN calendar_weeks c USING(week_no) GROUP BY c.season) SELECT season,total,affected,ROUND(affected*100.0/total,2) AS incidence_pct FROM totals JOIN affected USING(season);
