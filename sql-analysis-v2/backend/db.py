import json
import os
import certifi
from pathlib import Path
import pymysql

ROOT = Path(__file__).parent.parent
CONFIG = ROOT / "config.json"
DB = "sql_analysis_project"

def connect(cfg=None, database=DB):
    cfg = cfg or load_config()
    if os.getenv("DB_HOST") and os.getenv("DB_SSL", "true") != "false":
        cfg = {**cfg, "ssl_ca": certifi.where(), "ssl_verify_cert": True, "ssl_verify_identity": True}
    return pymysql.connect(database=database, cursorclass=pymysql.cursors.DictCursor, **cfg)

def load_config():
    if os.getenv("DB_HOST"):
        missing = [k for k in ("DB_USER", "DB_PASSWORD") if not os.getenv(k)]
        if missing:
            raise RuntimeError("Missing environment variables: " + ", ".join(missing))
        return {"host": os.environ["DB_HOST"].strip(), "port": int(os.getenv("DB_PORT", "4000")),
                "user": os.environ["DB_USER"].strip(), "password": os.environ["DB_PASSWORD"].strip()}
    if CONFIG.exists():
        return json.loads(CONFIG.read_text())
    raise RuntimeError("Database is not configured. Set DB_HOST, DB_PORT, DB_USER, DB_PASSWORD (on Render: Environment tab).")

def queries():
    out = []
    for block in (ROOT / "sql" / "queries.sql").read_text().split("-- name: ")[1:]:
        title, sql = block.split("\n", 1)
        out.append({"title": title, "sql": sql.strip().rstrip(";")})
    return out
