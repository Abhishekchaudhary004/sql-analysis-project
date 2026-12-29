# SQL Data Analysis Project (MySQL + FastAPI + HTML/JS)
Needs Python 3.10+ and a running MySQL 8 server. Demo data is synthetic.

Easy way (Windows): double-click run.bat and enter your MySQL password once.

Manual:

    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    python setup_db.py
    python -m uvicorn backend.main:app --port 8000

Queries live in sql/queries.sql (also runnable in MySQL Workbench: USE sql_analysis_project;).
The password is saved in plain text in config.json on your PC. Do not share or upload that file.

## Render deployment
Build: pip install -r requirements.txt
Start: uvicorn backend.main:app --host 0.0.0.0 --port $PORT
Environment: DB_HOST, DB_PORT (4000), DB_USER, DB_PASSWORD from a TiDB Cloud Starter instance (MySQL-compatible).
