#!/usr/bin/env python3
"""Summarize the supplied 2026–27 JMP listing (descriptive catalog only).

Usage:
  python scripts/summarize_jmp_candidates.py
  python scripts/summarize_jmp_candidates.py --input data/jmp_candidates_2026_27.csv --output outputs/jmp_summary.json

No candidate scores, rankings, inferred attributes, or recommendations are created.
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=ROOT / "data/jmp_candidates_2026_27.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "outputs/jmp_summary.json")
    args = parser.parse_args()

    with args.input.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    required = {"candidate_name", "university", "jmp_title"}
    if not rows or not required.issubset(rows[0]):
        raise SystemExit("Input CSV is empty or missing required columns: " + ", ".join(sorted(required)))

    for n, row in enumerate(rows, start=2):
        if any(not (row.get(field) or "").strip() for field in required):
            raise SystemExit(f"Missing required value on CSV line {n}")

    institutions = Counter(row["university"].strip() for row in rows)
    # Transparent broad keyword tags for descriptive browsing; papers may fit
    # multiple topics. This is a simple string search, not human-coded research.
    topic_terms = {
        "India / South Asia": ("india", "indian", "delhi", "india's"),
        "Climate / environment / agriculture": ("climate", "weather", "crop", "farm", "agricultur", "typhoon", "fisheries", "solar"),
        "Gender / health / safety": ("women", "girls", "gender", "maternal", "healthcare", "health outcomes", "spousal abuse", "safety"),
        "Labor / work / migration": ("labor", "labour", "work", "worker", "employment", "guestworker", "domestic work"),
        "Finance / firms / markets": ("credit", "financial", "finance", "firms", "firm ", "insurance", "capital", "market", "debt"),
        "AI / technology": (" ai ", "generative ai", "technology", "technical work"),
    }
    topic_counts = {
        topic: sum(any(term in f" {row['jmp_title'].lower()} " for term in terms) for row in rows)
        for topic, terms in topic_terms.items()
    }
    summary = {
        "record_count": len(rows),
        "distinct_university_labels": len(institutions),
        "university_label_counts": dict(sorted(institutions.items(), key=lambda item: (-item[1], item[0].casefold()))),
        "broad_title_keyword_counts_nonexclusive": topic_counts,
        "note": "Counts describe this supplied listing only. Keyword tags are simple, non-exclusive string matches; they are not validated classifications or population statistics.",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Records: {len(rows)}")
    print(f"Distinct university labels: {len(institutions)}")
    print(f"Wrote descriptive summary to {args.output}")


if __name__ == "__main__":
    main()
