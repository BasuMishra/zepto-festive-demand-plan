import sqlite3

def fetch_rows(sql):
    conn = sqlite3.connect("zepto_festive.db")
    conn.row_factory = sqlite3.Row
    rows = [dict(r) for r in conn.execute(sql).fetchall()]
    conn.close()
    return rows

# ---- write your code below this line ----


rows = fetch_rows("SELECT w.week_no,w.sku_id,s.category,w.units_sold,w.stockout_days,c.season FROM weekly_sales w JOIN skus s USING(sku_id) JOIN calendar_weeks c USING(week_no)")
def clean_values(rows, sku_id, first_week, last_week):
    return [r['units_sold'] for r in rows if r['sku_id']==sku_id and first_week<=r['week_no']<=last_week and r['stockout_days']==0]
def mean_of(values):
    return sum(values)/len(values)
ids = {}
for r in rows:
    ids[r['sku_id']]=r['category']
failures=0
lines=[]
sql_b={r['sku_id']:r['b'] for r in fetch_rows("SELECT sku_id, ROUND(AVG(units_sold), 2) AS b FROM weekly_sales WHERE week_no BETWEEN 77 AND 88 AND stockout_days = 0 GROUP BY sku_id")}
uplifts={}
for sid in sorted(ids):
    v=clean_values(rows,sid,77,88)
    b=round(mean_of(v),2)
    if b==sql_b[sid]: status='OK'
    else:
        status='MISMATCH'
        failures+=1
    lines.append(f"SKU {sid} | clean weeks {len(v)} | baseline {b:.2f} | SQL {sql_b[sid]:.2f} | {status}")
    pre=clean_values(rows,sid,25,36)
    fest=clean_values(rows,sid,37,40)
    if pre and fest: uplifts.setdefault(ids[sid],[]).append(mean_of(fest)/mean_of(pre))
counts={}
for r in rows:
    a=counts.setdefault(r['season'],[0,0])
    a[0]+=1
    if r['stockout_days']>0: a[1]+=1
expected={'Festive':22.5,'Regular':6.01}
for season in sorted(counts):
    total,affected=counts[season]
    pct=round(affected*100/total,2)
    if pct!=expected[season]: failures+=1
    lines.append(f"{season} | stock-out incidence {pct}%")
sql_u={r['category']:r['u'] for r in fetch_rows("WITH bp AS (SELECT sku_id, AVG(units_sold) AS a FROM weekly_sales WHERE week_no BETWEEN 25 AND 36 AND stockout_days = 0 GROUP BY sku_id), fp AS (SELECT sku_id, AVG(units_sold) AS a FROM weekly_sales WHERE week_no BETWEEN 37 AND 40 AND stockout_days = 0 GROUP BY sku_id) SELECT s.category, AVG(fp.a / bp.a) AS u FROM skus s JOIN bp ON s.sku_id = bp.sku_id JOIN fp ON s.sku_id = fp.sku_id GROUP BY s.category")}
for cat in sorted(uplifts):
    py=mean_of(uplifts[cat])
    if abs(py-sql_u[cat])<0.0001: status='OK'
    else:
        status='MISMATCH'
        failures+=1
    lines.append(f"{cat} | uplift {py:.4f} | SQL {sql_u[cat]:.4f} | {status}")
lines.append('ALL CHECKS PASSED' if failures==0 else f'CHECKS FAILED: {failures}')
print("\n".join(lines))
