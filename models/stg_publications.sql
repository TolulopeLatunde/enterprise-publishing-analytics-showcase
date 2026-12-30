select publication_id, journal_id, publication_year, citations from read_parquet('outputs/fct_publications.parquet')
