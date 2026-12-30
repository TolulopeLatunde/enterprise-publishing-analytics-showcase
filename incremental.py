"""Transactional local ingestion of synthetic publication batches."""
import hashlib
import json
import sqlite3
from pathlib import Path

def ingest(path: Path, batch: int, records: list[dict]) -> str:
    if type(batch) is not int or batch < 1:
        raise ValueError("Invalid batch")
    digest = hashlib.sha256(json.dumps(records, sort_keys=True).encode()).hexdigest()
    db = sqlite3.connect(path)
    try:
        with db:
            db.execute("CREATE TABLE IF NOT EXISTS batches (batch INTEGER PRIMARY KEY, digest TEXT NOT NULL)")
            db.execute("CREATE TABLE IF NOT EXISTS events (batch INTEGER, ordinal INTEGER, payload TEXT, PRIMARY KEY(batch,ordinal))")
            db.execute("CREATE TABLE IF NOT EXISTS publications (publication_id TEXT PRIMARY KEY, journal TEXT, publication_year INTEGER, citations INTEGER, batch INTEGER)")
            db.execute("CREATE TABLE IF NOT EXISTS quarantine (batch INTEGER, ordinal INTEGER, payload TEXT, reason TEXT, PRIMARY KEY(batch,ordinal))")
            db.execute("BEGIN IMMEDIATE")
            prior = db.execute("SELECT digest FROM batches WHERE batch=?", (batch,)).fetchone()
            if prior:
                if prior[0] != digest:
                    raise ValueError("Batch identity conflict")
                return "replayed"
            checkpoint = db.execute("SELECT coalesce(max(batch),0) FROM batches").fetchone()[0]
            if batch != checkpoint + 1:
                raise ValueError("Non-contiguous batch")
            seen = set()
            for i, record in enumerate(records):
                payload = json.dumps(record, sort_keys=True)
                db.execute("INSERT INTO events VALUES (?,?,?)", (batch,i,payload))
                pid = record.get("publication_id")
                journal = record.get("journal")
                year = record.get("publication_year")
                citations = record.get("citations")
                if not (isinstance(pid,str) and pid.startswith("demo:") and len(pid)>5 and isinstance(journal,str) and journal.strip() and type(year) is int and 1900<=year<=2100 and type(citations) is int and citations>=0):
                    db.execute("INSERT INTO quarantine VALUES (?,?,?,?)",(batch,i,payload,"invalid publication"))
                    continue
                if pid in seen:
                    raise ValueError("Duplicate publication within batch")
                seen.add(pid)
                db.execute("""INSERT INTO publications VALUES (?,?,?,?,?)
                    ON CONFLICT(publication_id) DO UPDATE SET journal=excluded.journal,
                    publication_year=excluded.publication_year,citations=excluded.citations,batch=excluded.batch""",
                    (pid,journal,year,citations,batch))
            db.execute("INSERT INTO batches VALUES (?,?)",(batch,digest))
        return "committed"
    finally:
        db.close()

def snapshot(path: Path) -> list[tuple]:
    with sqlite3.connect(path) as db:
        return db.execute("SELECT publication_id,journal,publication_year,citations,batch FROM publications ORDER BY publication_id").fetchall()
