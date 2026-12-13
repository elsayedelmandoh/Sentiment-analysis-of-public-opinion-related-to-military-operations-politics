"""Draw the run: what the corpus holds, what the scorer said, and how the rule did against
the hand labels.

    python scripts/make_figure.py
"""
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INK = "#16202b"
GREY = "#5b6773"
NEG = "#a8422f"
NEU = "#b9c4ce"
POS = "#3f6b4f"


def main():
    corpus = json.load(open(os.path.join(ROOT, "data/corpus.json"), encoding="utf-8"))
    rule = json.load(open(os.path.join(ROOT, "data/rule_vs_labels.json"), encoding="utf-8"))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 4.7), dpi=150,
                                   gridspec_kw={"width_ratios": [1.35, 1]})
    fig.patch.set_facecolor("white")

    cats = [("politics only\n(category 0)", 0), ("military operations\n(category 1)", 1)]
    labels = ["negative", "neutral", "positive"]
    colours = [NEG, NEU, POS]
    bottoms = [0, 0]
    for lab, colour in zip(labels, colours):
        vals = [sum(1 for r in corpus["items"] if r["category"] == c and r["sentiment"]["label"] == lab)
                for _, c in cats]
        ax1.bar([n for n, _ in cats], vals, bottom=bottoms, color=colour, label=lab, width=0.55)
        for i, v in enumerate(vals):
            if v >= 3:
                ax1.text(i, bottoms[i] + v / 2, str(v), ha="center", va="center",
                         color="white", fontsize=10)
        bottoms = [b + v for b, v in zip(bottoms, vals)]
    for i, (_, c) in enumerate(cats):
        total = sum(1 for r in corpus["items"] if r["category"] == c)
        ax1.text(i, bottoms[i] + 1.5, f"{total} headlines", ha="center", fontsize=9.5, color=GREY)
    ax1.set_xticks(range(len(cats)))
    ax1.set_xticklabels([n for n, _ in cats], fontsize=9.5)
    ax1.set_ylim(0, max(bottoms) * 1.18)
    ax1.set_ylabel("headlines", fontsize=9.5, color=GREY)
    ax1.set_title(f"VADER on {corpus['kept']} headlines collected from {corpus['feeds']} feeds",
                  fontsize=11.5, color=INK, loc="left")
    ax1.legend(frameon=False, fontsize=9)
    for side in ("top", "right"):
        ax1.spines[side].set_visible(False)
    ax1.tick_params(colors=GREY, labelsize=9)

    cells = [("caught", rule["tp"], POS), ("false alarm", rule["fp"], NEG),
             ("missed", rule["fn"], "#e0c07a"), ("correctly left", rule["tn"], NEU)]
    bars = ax2.bar([c[0] for c in cells], [c[1] for c in cells], color=[c[2] for c in cells], width=0.6)
    for b, (_, v, _) in zip(bars, cells):
        ax2.text(b.get_x() + b.get_width() / 2, v + 0.6, str(v), ha="center", fontsize=10.5, color=INK)
    ax2.set_ylim(0, max(c[1] for c in cells) * 1.25)
    ax2.set_title(f"Rule against {rule['sample']} hand labels: precision {rule['precision']:.2f}, "
                  f"recall {rule['recall']:.2f}", fontsize=11.5, color=INK, loc="left")
    ax2.set_ylabel("headlines", fontsize=9.5, color=GREY)
    for side in ("top", "right"):
        ax2.spines[side].set_visible(False)
    ax2.tick_params(colors=GREY, labelsize=9)

    fig.text(0.01, 0.005,
             "Headlines from eight public world-news feeds, sorted by keyword rule and scored with VADER. "
             "The hand labels are the author's own, published in data/sample_to_label.csv. "
             "From data/corpus.json and data/rule_vs_labels.json.",
             fontsize=7.4, color=GREY)
    fig.tight_layout(rect=(0, 0.035, 1, 1))
    out = os.path.join(ROOT, "docs/figures/run.png")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    fig.savefig(out, facecolor="white")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
