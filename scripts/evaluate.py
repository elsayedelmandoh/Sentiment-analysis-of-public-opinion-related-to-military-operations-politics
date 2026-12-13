"""Compare the two-category rule against the hand labels on the 60-row sample.

    python scripts/evaluate.py
"""
import csv
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(ROOT, "data/sample_to_label.csv")
rows = list(csv.DictReader(open(path, encoding="utf-8")))

tp = fp = fn = tn = 0
disagreements = []
for r in rows:
    rule = 1 if int(r["rule_category"]) == 1 else 0
    hand = int(r["military_in_operations"])
    if rule and hand:
        tp += 1
    elif rule and not hand:
        fp += 1
        disagreements.append((r["title"], "rule says military, hand says politics"))
    elif hand and not rule:
        fn += 1
        disagreements.append((r["title"], "hand says military, rule missed it"))
    else:
        tn += 1

precision = tp / (tp + fp) if tp + fp else 0.0
recall = tp / (tp + fn) if tp + fn else 0.0
f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
accuracy = (tp + tn) / len(rows)

out = {
    "sample": len(rows),
    "hand_positives": tp + fn,
    "rule_positives": tp + fp,
    "tp": tp, "fp": fp, "fn": fn, "tn": tn,
    "precision": round(precision, 3),
    "recall": round(recall, 3),
    "f1": round(f1, 3),
    "accuracy": round(accuracy, 3),
    "disagreements": [{"title": t, "why": w} for t, w in disagreements],
}
with open(os.path.join(ROOT, "data/rule_vs_labels.json"), "w", encoding="utf-8") as fh:
    json.dump(out, fh, indent=2, ensure_ascii=False)

print(f"sample {out['sample']}, hand positives {out['hand_positives']}, rule positives {out['rule_positives']}")
print(f"tp {tp}  fp {fp}  fn {fn}  tn {tn}")
print(f"precision {precision:.2f}  recall {recall:.2f}  f1 {f1:.2f}  accuracy {accuracy:.2f}")
print()
for d in out["disagreements"]:
    print(f"  {d['why']}: {d['title'][:90]}")
