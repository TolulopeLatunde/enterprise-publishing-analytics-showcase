"""Generate a standalone synthetic stakeholder report."""
from pathlib import Path
from html import escape
import duckdb

def report(output=Path("outputs")):
    with duckdb.connect(str(output/"analytics.duckdb"),read_only=True) as db:
        rows=db.execute("SELECT journal, publication_year, publications, citations FROM mart_journal_year JOIN dim_journals USING(journal_id) ORDER BY journal,publication_year").fetchall()
    n=sum(r[2] for r in rows)
    c=sum(r[3] for r in rows)
    body="".join("<tr>"+"".join(f"<td>{escape(str(v))}</td>" for v in r)+"</tr>" for r in rows)
    (output/"report.html").write_text(f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Publishing analytics demo</title><style>body{{font:16px system-ui;max-width:900px;margin:40px auto;padding:20px;color:#183047}}table{{border-collapse:collapse;width:100%}}td,th{{padding:12px;border-bottom:1px solid #ccd5df;text-align:left}}.kpi{{display:flex;gap:40px;flex-wrap:wrap}}strong{{font-size:32px;display:block}}</style><h1>Publishing analytics</h1><p>Synthetic demonstration only — not business results.</p><div class="kpi"><p><strong>{n}</strong>Publications</p><p><strong>{c}</strong>Citations</p><p><strong>{c/n if n else 0:.2f}</strong>Citations per publication</p></div><h2>Journal performance by year</h2><table><thead><tr><th>Journal</th><th>Year</th><th>Publications</th><th>Citations</th></tr></thead><tbody>{body}</tbody></table><p>Citations represent latest source snapshots, not citation events or research quality.</p></html>""",encoding="utf-8")
if __name__=="__main__":
    report()
