from threading import Lock
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from .db import ROOT, connect, queries
from .seed import seed

lock, done = Lock(), False

app = FastAPI(title="SQL Data Analysis")

@app.get("/")
def home():
    return FileResponse(ROOT / "frontend" / "index.html")

@app.get("/api/queries")
def list_queries():
    return [q["title"] for q in queries()]

@app.get("/api/queries/{n}")
def run_query(n: int):
    all_q = queries()
    if not 0 <= n < len(all_q):
        raise HTTPException(404, "Unknown report")
    global done
    try:
        with lock:
            if not done:
                seed()
                done = True
        with connect() as con, con.cursor() as cur:
            cur.execute(all_q[n]["sql"])
            rows = cur.fetchall()
    except Exception as e:
        raise HTTPException(500, f"Database error: {e}")
    return {**all_q[n], "rows": rows}
