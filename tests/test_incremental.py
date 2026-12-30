import sqlite3
import pytest
from incremental import ingest, snapshot

def record(citations=2):
    return dict(publication_id="demo:001",journal="Journal A",publication_year=2024,citations=citations)

def test_revision_replay_and_quarantine(tmp_path):
    path=tmp_path/"state.sqlite"
    assert ingest(path,1,[record()])=="committed"
    assert ingest(path,1,[record()])=="replayed"
    assert ingest(path,2,[record(5),record(-1)])=="committed"
    assert snapshot(path)==[("demo:001","Journal A",2024,5,2)]
    with sqlite3.connect(path) as db:
        assert db.execute("SELECT count(*) FROM quarantine").fetchone()[0]==1
        assert db.execute("SELECT count(*) FROM events").fetchone()[0]==3

def test_conflict_gap_and_rollback(tmp_path):
    path=tmp_path/"state.sqlite"
    ingest(path,1,[record()])
    for batch,records in [(1,[record(3)]),(3,[record()]),(2,[record(3),record(4)])]:
        with pytest.raises(ValueError):
            ingest(path,batch,records)
    assert snapshot(path)==[("demo:001","Journal A",2024,2,1)]
    assert ingest(path,2,[record(7)])=="committed"
