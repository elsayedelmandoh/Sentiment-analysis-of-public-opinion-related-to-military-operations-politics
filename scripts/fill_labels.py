"""Fill the hand labels for the 60-row sample.

1 = the headline concerns military operations (armed forces in action, a strike, a
deployment, weapons in use, military casualties), 0 = politics without them.

Labelled by reading the title and the summary only, before looking at what the rule said.
"""
import csv

LABELS = {
    5: 1, 25: 1, 29: 1, 33: 1, 36: 1, 37: 1, 38: 1, 40: 1, 46: 1, 47: 1, 50: 1, 51: 1,
}
NOTES = {
    16: "a legal case about an armed group's explosives, not armed action",
    18: "an explosion at a weapons factory, an industrial accident",
    28: "arms sales to a military at war, not operations",
    43: "a new prime minister who was a military chief, politics not operations",
    6: "political violence against a candidate, not military operations",
}

path = "data/sample_to_label.csv"
rows = list(csv.DictReader(open(path, encoding="utf-8")))
for row in rows:
    i = int(row["id"])
    row["military_in_operations"] = str(LABELS.get(i, 0))
    row["note"] = NOTES.get(i, "")
with open(path, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
print(f"labelled {len(rows)} rows, {sum(LABELS.values())} positive")
