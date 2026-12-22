"""All SQLite code for StockWise AI."""
import json
import sqlite3
from pathlib import Path

FOLDER = Path(__file__).resolve().parent
DB_PATH = FOLDER / "stockwise.db"


def connect_db():
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    return db


def init_db():
    with connect_db() as db:
        db.executescript((FOLDER / "schema.sql").read_text(encoding="utf-8"))


def load_state():
    with connect_db() as db:
        return db.execute("SELECT state_json, updated_at FROM app_state WHERE id=1").fetchone()


def store_state(state):
    state_json = json.dumps(state, ensure_ascii=False, separators=(",", ":"))
    with connect_db() as db:
        db.execute("""INSERT INTO app_state(id,state_json,updated_at)
            VALUES(1,?,CURRENT_TIMESTAMP)
            ON CONFLICT(id) DO UPDATE SET state_json=excluded.state_json,
            updated_at=CURRENT_TIMESTAMP""", (state_json,))

        # Maintain searchable SQLite tables as well as the full application snapshot.
        db.execute("DELETE FROM products")
        for p in state.get("products", []):
            if not isinstance(p, dict) or not p.get("id"):
                continue
            db.execute("""INSERT INTO products
                (product_id,name,category,cost,price,stock,supplier,expiry,product_json)
                VALUES(?,?,?,?,?,?,?,?,?)""", (
                str(p.get("id")), str(p.get("name", "Unnamed product")),
                str(p.get("cat", "")), float(p.get("cost", 0) or 0),
                float(p.get("price", 0) or 0), float(p.get("stock", 0) or 0),
                str(p.get("supplier", "")), str(p.get("expiry", "")),
                json.dumps(p, ensure_ascii=False)))

        db.execute("DELETE FROM daily_sales")
        for sale_date, entries in state.get("daily", {}).items():
            if not isinstance(entries, dict):
                continue
            for product_id, values in entries.items():
                if not isinstance(values, dict):
                    continue
                db.execute("""INSERT OR REPLACE INTO daily_sales
                    (sale_date,product_id,opening_stock,received,sold,returns,damaged)
                    VALUES(?,?,?,?,?,?,?)""", (
                    str(sale_date), str(product_id), float(values.get("open", 0) or 0),
                    float(values.get("received", 0) or 0), float(values.get("sold", 0) or 0),
                    float(values.get("returns", 0) or 0), float(values.get("damaged", 0) or 0)))

        db.execute("DELETE FROM sales_history")
        for product_id, days in state.get("imported", {}).items():
            for sale_date, row in days.items():
                db.execute("INSERT INTO sales_history VALUES(?,?,?,?)",
                           (product_id, sale_date, row[0], row[1]))

        db.execute("DELETE FROM festival_events")
        for event in state.get("events", []):
            if not isinstance(event, dict):
                continue
            db.execute("""INSERT INTO festival_events(name,event_date,category,demand_lift)
                VALUES(?,?,?,?)""", (str(event.get("name", "")),
                str(event.get("date", "")), str(event.get("cat", "")),
                float(event.get("lift", 0) or 0)))
