"""Local setup only. On Render the app sets up the database by itself."""
import json
from getpass import getpass
from backend.db import CONFIG
from backend.seed import seed

cfg = json.loads(CONFIG.read_text()) if CONFIG.exists() else {
    "host": "localhost", "port": 3306, "user": input("MySQL user [root]: ").strip() or "root",
    "password": getpass("MySQL password (typing stays hidden): ")}
seed(cfg)
CONFIG.write_text(json.dumps(cfg))
print("Database ready")
