# Academic Job Market Paper Listing 2026–27

This repository includes a normalized CSV and simple tools for browsing and summarizing the candidate, institution, and paper-title listing supplied to the project.

## Files

- `JMP Data 2026-27` — source listing in its supplied text format.
- `data/jmp_candidates_2026_27.csv` — normalized, machine-readable table of 61 supplied records (including the latest 18 additions).
- `web/jmp-candidates-2026-27.html` — searchable, filterable HTML table; reads the normalized CSV.
- `scripts/summarize_jmp_candidates.py` — Python descriptive summary of record and institution-label counts and broad title keyword counts.
- `scripts/summarize_jmp_candidates.R` — base-R institution-label frequency summary.

## Browse as a table

Open `web/jmp-candidates-2026-27.html`. It provides a searchable table of candidate, university/department, and job-market paper title. To run locally, serve the repository root over HTTP:

```bash
python -m http.server 8000
```

Then visit `http://localhost:8000/web/jmp-candidates-2026-27.html`.

## Run the Python summary

From the repository root:

```bash
python scripts/summarize_jmp_candidates.py
```

Optional input/output paths:

```bash
python scripts/summarize_jmp_candidates.py --input data/jmp_candidates_2026_27.csv --output outputs/jmp_summary.json
```

## Run the R summary

```bash
Rscript scripts/summarize_jmp_candidates.R
```

The R script writes `outputs/jmp_summary_by_university.csv`.

## Data and interpretation notes

The dataset is a transcription of supplied listing records, not a verified or necessarily complete placement roster. It describes only these listed records and is not a representative sample of candidates or institutions. Names, institution labels, and paper titles are presented as supplied/normalized for readability; verify them against authoritative sources before reuse.

The HTML is a directory, not an evaluation. The scripts compute descriptive counts only. Keyword tags are simple, non-exclusive string matches, not validated classifications. No candidate score, ranking, inferred personal attributes, or recommendations are generated.
