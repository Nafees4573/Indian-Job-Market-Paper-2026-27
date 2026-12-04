# Academic Job Market Paper Listing 2026–27

This repository includes a normalized CSV and simple tools for browsing and summarizing the candidate, institution, and paper-title listing supplied to the project.

## Files added

- `data/jmp_candidates_2026_27.csv` — 43 supplied listing records in machine-readable form.
- `web/jmp-candidates-2026-27.html` — searchable HTML catalog; reads the CSV via a relative path.
- `scripts/summarize_jmp_candidates.py` — Python descriptive summary of record and institution-label counts, plus explicitly heuristic, non-exclusive paper-title keyword counts.
- `scripts/summarize_jmp_candidates.R` — base-R institution-label frequency summary.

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

## Preview the HTML catalog locally

The page loads its CSV using `fetch`, so serve the repository over HTTP rather than opening the HTML directly as a `file://` URL:

```bash
python -m http.server 8000
```

Then open `http://localhost:8000/web/jmp-candidates-2026-27.html`. The same page can be hosted on GitHub Pages after Pages is configured.

## Data and interpretation notes

The dataset is a transcription of the repository's supplied listing, not a verified or necessarily complete placement roster. It describes only these listed records and is not a representative sample. University/department labels have been lightly standardized, punctuation in paper titles normalized, and the obvious missing first letter in Ammu Lavanya's supplied title (“nternational…”) corrected to “International…”. Verify candidate names, affiliations, titles, and current status from official sources before publication or consequential use.

The HTML is a search/filter directory only. The scripts compute descriptive counts; keyword labels are simple text searches and may overlap. No candidate score, ranking, inferred personal attribute, fit assessment, or recommendation is generated.
