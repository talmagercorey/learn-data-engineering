# A Complete Data Engineering Pipeline Showcasing that an Economic Consultant can work in Data Engineering hehe!!!!

**The idea:** You'll build one real pipeline (BLS unemployment and inflation data) from scratch.
Each phase adds a new tool to the same project, so by the end you'll have a GitHub repo that
shows every skill and a pipeline you can explain line by line in an interview.

Pace: about 10–15 hours a week. Each lesson takes 1–3 sessions. Don't skip the exercises.
That's where the learning happens.

| Phase | Weeks | You'll learn | What you build |
|---|---|---|---|
| 1. Python + Git | 1–2 | Running Python scripts, venvs, pandas, Git and GitHub | A script that pulls BLS data to CSV, pushed to GitHub |
| 2. PostgreSQL | 3–4 | Loading data from Python, tables, keys, upserts | The script loads into a Postgres database instead of a CSV |
| 3. AWS | 5–6 | S3, RDS Postgres, IAM basics | Raw files land in S3; tables live in RDS |
| 4. Airflow | 7–8 | DAGs, tasks, scheduling, retries | Airflow runs extract → load → transform every month |
| 5. Spark + Databricks | 9–11 | PySpark, Delta tables, bronze/silver/gold | The full labor-market pipeline (the one in your Claude project) |
| 6. Show it off | 12 | README, diagram, LinkedIn post | A portfolio project you can talk through |

## Lessons
- [x] `lesson-01/` — Your first extract script (Python setup + BLS API → CSV)
- [ ] `lesson-02/` — Git and GitHub: put your project online
- [ ] `lesson-03/` — Python for R users: pandas cleaning and functions
- [ ] `lesson-04/` — Load to PostgreSQL
- …more added as you go

When you finish a lesson, tell Claude "done with lesson N" (paste any errors), and it will check your work and write the next one.
