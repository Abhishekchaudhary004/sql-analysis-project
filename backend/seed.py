"""Creates the database and demo data once."""
import random
from datetime import date, timedelta
from .db import DB, ROOT, connect

PRODUCTS = {"Electronics": [("Laptop", 55000), ("Monitor", 12000), ("Headphones", 2500), ("Keyboard", 900)],
            "Furniture": [("Desk", 9000), ("Chair", 4500), ("Bookshelf", 3500), ("Lamp", 1200)],
            "Stationery": [("Notebook", 80), ("Pen Set", 150), ("Paper Ream", 350), ("Stapler", 120)]}

def ready(cfg):
    try:
        with connect(cfg) as con, con.cursor() as cur:
            cur.execute("SELECT COUNT(*) AS n FROM order_items")
            return cur.fetchone()["n"] > 0
    except Exception:
        return False

def seed(cfg=None):
    if ready(cfg):
        return
    with connect(cfg, database=None) as server, server.cursor() as cur:
        cur.execute(f"CREATE DATABASE IF NOT EXISTS {DB}")
    r = random.Random(42)
    with connect(cfg) as con, con.cursor() as cur:
        for stmt in (ROOT / "sql" / "schema.sql").read_text().split(";"):
            if stmt.strip():
                cur.execute(stmt)
        cur.executemany("INSERT INTO customers VALUES (%s,%s,%s)",
            [(i, f"Customer {i:03d}", r.choice(["North", "South", "East", "West"])) for i in range(1, 301)])
        products = [(n, c, p) for c, items in PRODUCTS.items() for n, p in items]
        cur.executemany("INSERT INTO products VALUES (%s,%s,%s,%s)",
            [(i, *row) for i, row in enumerate(products, 1)])
        orders = [(i, r.randint(1, 300), date(2025, 1, 1) + timedelta(r.randrange(365))) for i in range(1, 3001)]
        cur.executemany("INSERT INTO orders VALUES (%s,%s,%s)", orders)
        items = [(o[0], pid, r.randint(1, 5)) for o in orders for pid in r.sample(range(1, 13), r.randint(1, 3))]
        cur.executemany("INSERT INTO order_items (order_id, product_id, quantity) VALUES (%s,%s,%s)", items)
        con.commit()
