"""Rewrite the hand-labelling sample from data/corpus.json, with the summary included.

Labelling from the title alone would compare a title-only judgement against a rule that
reads title and summary, so the sample carries both.
"""
import csv
import json
import random

data = json.load(open("data/corpus.json", encoding="utf-8"))
rows = data["items"]
random.seed(7)
sample = random.sample(rows, 60)
with open("data/sample_to_label.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["id", "source", "title", "summary", "rule_category", "military_in_operations", "note"])
    for i, r in enumerate(sample, start=1):
        w.writerow([i, r["source"], r["title"], (r.get("summary") or "")[:240], r["category"], "", ""])
print("rows", len(sample), "rule category 1:", sum(1 for r in sample if r["category"] == 1))
