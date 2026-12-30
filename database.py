"""SQLite operations (all queries are parameterised)."""
import sqlite3
from contextlib import closing
from datetime import datetime
from config import DB_PATH

def query(sql, args=()):
    with closing(sqlite3.connect(DB_PATH)) as con:
        con.row_factory = sqlite3.Row
        with con:
            cur = con.execute(sql, args)
            return cur.fetchall() if cur.description else cur.lastrowid

def init_db():
    query("""CREATE TABLE IF NOT EXISTS incidents(id INTEGER PRIMARY KEY AUTOINCREMENT,
          description TEXT, category TEXT, score REAL, severity TEXT, explanation TEXT,
          indicators TEXT, scores TEXT, created TEXT)""")

def add(text, r):
    return query("INSERT INTO incidents(description,category,score,severity,explanation,indicators,scores,created)"
                 " VALUES(?,?,?,?,?,?,?,?)", (text, r["category"], r["score"], r["severity"], r["explanation"],
                 r["indicators"], r["scores"], datetime.now().strftime("%Y-%m-%d %H:%M:%S")))

def search(q="", category=""):
    return query("SELECT * FROM incidents WHERE description LIKE ? AND (?='' OR category=?) ORDER BY id DESC",
                 (f"%{q}%", category, category))

def stats():
    rows = query("SELECT category, COUNT(*) n, ROUND(AVG(score),1) avg, SUM(severity='High') high"
                 " FROM incidents GROUP BY category")
    trend = query("SELECT substr(created,1,10) day, COUNT(*) n FROM incidents GROUP BY day ORDER BY day")
    by = {r["category"]: dict(r) for r in rows}
    return by, sum(r["n"] for r in rows), {r["day"]: r["n"] for r in trend}
