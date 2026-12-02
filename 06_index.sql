-- Before: [(2, 0, 0, 'SCAN weekly_sales')]
-- After: [(3, 0, 0, 'SEARCH weekly_sales USING INDEX idx_ws_sku (sku_id=?)')]
-- sku_id supports selective lookup across weeks.
DROP INDEX IF EXISTS idx_ws_sku;
EXPLAIN QUERY PLAN SELECT * FROM weekly_sales WHERE sku_id = 13;
CREATE INDEX idx_ws_sku ON weekly_sales(sku_id);
EXPLAIN QUERY PLAN SELECT * FROM weekly_sales WHERE sku_id = 13;
