"""Extract orders, clean them, quarantine bad rows, load warehouse.
Run: python3 src/ingestion/api_extractor.py
Idempotent: running again gives same correct result, no duplicates.
"""
import csv, json, sqlite3, os
SAMPLE=[{"order_id":1,"customer_id":101,"amount":"120.50","order_date":"2026-12-26"},
{"order_id":2,"customer_id":102,"amount":"80","order_date":"2026-12-26"},
{"order_id":2,"customer_id":102,"amount":"80","order_date":"2026-12-26"},
{"order_id":3,"customer_id":None,"amount":"50","order_date":"2026-12-26"},
{"order_id":4,"customer_id":104,"amount":"bad","order_date":"2026-12-26"}]
def clean(rows):
    good, bad, seen = [], [], set()
    for r in rows:
        try:
            oid=int(r["order_id"]); cid=int(r["customer_id"]); amt=float(r["amount"])
            if amt < 0: raise ValueError("negative amount")
        except Exception as e:
            bad.append((json.dumps(r), str(e))); continue
        if oid in seen: continue
        seen.add(oid); good.append((oid,cid,amt,r["order_date"]))
    return good,bad
def load(db_path="data/warehouse.db", rows=None):
    os.makedirs(os.path.dirname(db_path) or ".", exist_ok=True)
    good,bad=clean(rows or SAMPLE)
    con=sqlite3.connect(db_path); cur=con.cursor()
    cur.executescript("""
    DROP TABLE IF EXISTS bronze_orders; DROP TABLE IF EXISTS stg_orders;
    DROP TABLE IF EXISTS fct_sales; DROP TABLE IF EXISTS quarantine_orders;
    CREATE TABLE bronze_orders(order_id INT, customer_id INT, amount REAL, order_date TEXT);
    CREATE TABLE stg_orders AS SELECT * FROM bronze_orders WHERE 0;
    CREATE TABLE quarantine_orders(raw TEXT, reason TEXT);
    """)
    cur.executemany("INSERT INTO bronze_orders VALUES (?,?,?,?)", good)
    cur.execute("INSERT INTO stg_orders SELECT * FROM bronze_orders")
    cur.execute("CREATE TABLE fct_sales AS SELECT order_date, COUNT(*) orders, SUM(amount) revenue FROM stg_orders GROUP BY order_date")
    cur.executemany("INSERT INTO quarantine_orders VALUES (?,?)", bad)
    con.commit(); con.close()
    return len(good), len(bad)
if __name__=="__main__":
    g,b=load(); print(f"Loaded good rows: {g} | Quarantine bad rows: {b} | Warehouse: data/warehouse.db")
