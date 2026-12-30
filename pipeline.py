"""Independent synthetic publishing analytics demonstration."""
from pathlib import Path
import duckdb
from incremental import ingest, snapshot

def run(output: Path):
    output.mkdir(parents=True, exist_ok=True)
    with duckdb.connect() as db:
        state = output / "state.sqlite"
        def record(pid, journal, year, citations):
            return dict(publication_id=pid,journal=journal,publication_year=year,citations=citations)
        ingest(state,1,[record("demo:001","Journal A",2024,2),record("demo:002","Journal B",2025,0)])
        ingest(state,2,[record("demo:001","Journal A",2024,5),record("demo:003","Journal A",2025,3),record("demo:004","Journal B",2025,1)])
        db.execute("CREATE TABLE silver(publication_id VARCHAR,journal VARCHAR,publication_year INTEGER,citations INTEGER,batch_id INTEGER)")
        db.executemany("INSERT INTO silver VALUES (?,?,?,?,?)",snapshot(state))
        db.execute("""CREATE TABLE dim_journal AS SELECT row_number() OVER(ORDER BY journal) journal_id,journal
          FROM (SELECT DISTINCT journal FROM silver)""")
        db.execute("""CREATE TABLE fct_publications AS SELECT publication_id,journal_id,publication_year,citations
          FROM silver JOIN dim_journal USING(journal)""")
        db.execute("""CREATE TABLE mart_journal_year AS SELECT journal_id,publication_year,
          count(*) publications,sum(citations) citations FROM fct_publications GROUP BY ALL""")
        assert db.execute("SELECT count(*)=count(DISTINCT publication_id) AND min(citations)>=0 FROM fct_publications").fetchone()[0]
        assert db.execute("SELECT (SELECT count(*) FROM silver)=(SELECT sum(publications) FROM mart_journal_year)").fetchone()[0]
        assert db.execute("SELECT (SELECT sum(citations) FROM silver)=(SELECT sum(citations) FROM mart_journal_year)").fetchone()[0]
        for table in ("dim_journal","fct_publications","mart_journal_year"):
            db.execute(f"COPY {table} TO ? (FORMAT PARQUET)", [str(output / f"{table}.parquet")])
if __name__ == "__main__":
    run(Path("outputs"))
