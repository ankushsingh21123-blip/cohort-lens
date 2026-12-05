# CohortLens

Small data-analysis service in pure Python (standard library only): descriptive statistics, group-by aggregates, Pearson correlation, least-squares regression and z-score outlier detection over a synthetic subscriber table.

- `analysis/stats.py` the statistics
- `analysis/data.py` deterministic synthetic data generator (churn depends on plan, sessions, tickets and channel by construction)
- `api/index.py` JSON API: `/api/summary`, `/api/groupby?by=plan&value=churned`, `/api/corr`, `/api/outliers`
- `public/index.html` small explorer page
- `tests/` 7 unit tests: `python -m unittest discover -s tests`

The data is synthetic and the relationships were written into the generator, so the numbers show the pipeline works, not real customer behaviour. AI assistance was used while building this project.

Deployed on Vercel (Python serverless API + static page).
