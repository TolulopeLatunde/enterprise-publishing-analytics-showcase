select journal_id, publication_year, count(*) as publications, sum(citations) as citations from {{ ref('fct_publications') }} group by 1,2
