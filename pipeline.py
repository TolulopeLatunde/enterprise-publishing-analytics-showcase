"""Independent synthetic publishing analytics demonstration."""
from pathlib import Path
import duckdb

def run(output: Path):
    output.mkdir(parents=True, exist_ok=True)
    with duckdb.connect() as db:
        db.execute("""
        CREATE TABLE source_events AS SELECT * FROM (VALUES
          ('demo:001','Journal A',2024,2,1),
          ('demo:002','Journal B',2025,0,1),
          ('demo:001','Journal A',2024,5,2),
          ('demo:003','Journal A',2025,3,2),
          ('demo:004','Journal B',2025,1,2)
        ) t(publication_id,journal,publication_year,citations,batch_id)
        """)
        db.execute("""CREATE TABLE silver AS SELECT * FROM source_events
          QUALIFY row_number() OVER(PARTITION BY publication_id ORDER BY batch_id DESC)=1""")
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
