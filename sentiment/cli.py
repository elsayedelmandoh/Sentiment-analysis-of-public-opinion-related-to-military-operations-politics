"""Collect, classify, score, and write the corpus and a sample for hand labelling.

    python -m sentiment.cli
    python -m sentiment.cli --sample 60 --seed 7
"""
import argparse
import csv
import json
import os
import random
import sys

from .classify import classify, prefilter
from .collect import collect
from .scoring import score


def main(argv=None):
    ap = argparse.ArgumentParser(description="Collect headlines, sort them, score sentiment.")
    ap.add_argument("--out", default="data/corpus.json")
    ap.add_argument("--sample", type=int, default=60, help="headlines to draw for hand labelling")
    ap.add_argument("--seed", type=int, default=7)
    args = ap.parse_args(argv)

    items, errors = collect()
    print(f"collected {len(items)} headlines from {len({i['source'] for i in items})} feeds")
    for e in errors:
        print(f"  feed failed: {e['source']}: {e['error']}")

    kept = [i for i in items if prefilter(i)]
    print(f"kept {len(kept)} of {len(items)} after the politics-and-military filter")

    rows = []
    for item in kept:
        row = dict(item)
        row.update(classify(item))
        row["sentiment"] = score(f"{item['title']}. {item['summary']}")
        rows.append(row)

    cat1 = sum(1 for r in rows if r["category"] == 1)
    print(f"category 1 (military operations): {cat1}")
    print(f"category 0 (politics only):       {len(rows) - cat1}")
    for label in ("negative", "neutral", "positive"):
        n = sum(1 for r in rows if r["sentiment"]["label"] == label)
        print(f"  sentiment {label:<9} {n}")

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    payload = {
        "feeds": len({i["source"] for i in items}),
        "collected": len(items),
        "kept": len(rows),
        "category_1": cat1,
        "category_0": len(rows) - cat1,
        "feed_errors": errors,
        "items": rows,
    }
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=2)

    random.seed(args.seed)
    sample = random.sample(rows, min(args.sample, len(rows)))
    sample_path = "data/sample_to_label.csv"
    with open(sample_path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "source", "title", "rule_category", "military_in_operations", "note"])
        for i, r in enumerate(sample, start=1):
            w.writerow([i, r["source"], r["title"], r["category"], "", ""])
    print()
    print(f"wrote {args.out}")
    print(f"wrote {sample_path} ({len(sample)} rows to label by hand)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
