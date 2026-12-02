-- Counts: 21, 92, 1760, 20; Festive 8, Regular 84
SELECT COUNT(*) FROM skus;
SELECT COUNT(*) FROM calendar_weeks;
SELECT COUNT(*) FROM weekly_sales;
SELECT COUNT(*) FROM committed_orders;
SELECT season, COUNT(*) FROM calendar_weeks GROUP BY season;
