# Job Skill Analytics

Explore skills across job postings and get personalized skill recommendations using `jobs.csv`.

## Run the app

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

Then open http://localhost:8501 in your browser.

## Pages

- **Home** — Overview, total jobs, top skills chart, sample jobs.
- **Skill Explorer** — Pick a focus skill to see co-occurring skills and matching jobs; filter by level, type, and city.
- **Personalized Path** — Get recommendations by:
  - **Skills you have** — Suggests skills that often appear in job postings together with yours.
  - **Target role** — Enter a job title (e.g. Data Scientist) to see the top skills for that role.

## Data

Uses `job_skills` (comma-separated) and, when missing, keywords from `job_summary`.  
`skill_utils.py` handles loading, parsing, and filtering; `skill_analysis.py` can be run alone for a quick top-skills chart (`python skill_analysis.py`).
