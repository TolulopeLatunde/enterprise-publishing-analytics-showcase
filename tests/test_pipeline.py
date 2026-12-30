import duckdb
from pipeline import run

def test_reconciliation(tmp_path):
    run(tmp_path)
    with duckdb.connect() as db:
        fact = str(tmp_path / "fct_publications.parquet")
        assert db.execute("SELECT count(*),sum(citations) FROM read_parquet(?)",[fact]).fetchone()==(4,9)
        assert db.execute("SELECT citations FROM read_parquet(?) WHERE publication_id='demo:001'",[fact]).fetchone()==(5,)

def test_repeatable(tmp_path):
    run(tmp_path)
    run(tmp_path)
    with duckdb.connect() as db:
        assert db.execute("SELECT sum(publications) FROM read_parquet(?)",[str(tmp_path/"mart_journal_year.parquet")]).fetchone()[0]==4
