# Sentiment analysis of public opinion related to military operations and politics

The ITC 2023 proposal for a system that sorts social media posts into two categories, politics without military operations and politics with them, and scores the sentiment of each to surface public opinion. This repository holds the proposal and a working version of the pipeline over public news headlines.

The proposal is a team submission: Elsayed Mohamed Elsayed Elmandoh, AbdElrahman Amer Hussien Amer Bishr, AI Engineer, and Norhan Farid Elsabahy Youssef Elnady, students in the Faculty of Artificial Intelligence at the Egyptian Russian University - [LinkedIn](https://www.linkedin.com/in/norhan-elnady-4a446122a/), with Prof. Dr. Saeed Hassan Ibrahim Saeed as advisor. The pipeline built here is Elsayed's own; it is not the team's work and does not publish it.

## What runs now

```bash
python -m sentiment.cli          # collect, classify, score; writes data/corpus.json
python scripts/evaluate.py       # the rule against the hand labels
python scripts/make_figure.py    # docs/figures/run.png
```

- **Collection.** Eight public world-news feeds, 234 headlines in one run. The proposal is about social-media posts; the platforms need API access this build does not have, so the corpus is what the open web publishes.
- **The two-category rule.** A keyword filter keeps the headlines that mention politics or the military at all, then any headline reaching a military term goes to category 1. The word lists are short and sit in `sentiment/classify.py` so a reader can see exactly what the rule reacts to.
- **Sentiment.** VADER, the published lexicon and rule set for short text, used as-is. No model is trained or fine-tuned here.

## The result

One run, 13 December 2026:

| | |
| --- | --- |
| Headlines collected | 234 from 8 feeds |
| Kept after the politics-and-military filter | **126** |
| Category 1, military operations | 55 |
| Category 0, politics only | 71 |
| Mean sentiment, category 1 | **-0.392** compound |
| Mean sentiment, category 0 | **+0.054** compound |

Two findings worth stating plainly:

- **The split is real.** Headlines that reach a military term score markedly negative and those that stay political sit around neutral. That is the separation the proposal is built to find, measured rather than assumed.
- **VADER is a poor fit for news headlines.** It scored 35 of the 71 politics-only headlines positive, because a lexicon built for social posts reads words like "win", "support" and "deal" as warm. A production version needs a scorer trained on news, which the proposal's own plan calls for and this build does not have.

## The rule against hand labels

Sixty of the 126 headlines were drawn at random and labelled by hand for one factual question: does this headline concern military operations? The labels are in `data/sample_to_label.csv`, with a note on every borderline call, so anyone can check them.

| | |
| --- | --- |
| Caught | 12 |
| False alarm | 10 |
| Missed | 0 |
| Correctly left alone | 38 |
| Precision | **0.55** |
| Recall | **1.00** |
| F1 | 0.71 |
| Accuracy | 0.83 |

The rule never misses a military-operations headline in the sample, and it over-fires on political stories that carry a military title: a new prime minister who was a military chief, an arms industry selling abroad, an explosion at a weapons factory. That is the cost of a keyword rule, measured.

## The figure

![Sentiment by category, and the rule against the hand labels](docs/figures/run.png)

Left: the 126 headlines by category, split by what VADER said. Right: the rule's outcome against the 60 hand labels. Drawn by `scripts/make_figure.py` from `data/corpus.json` and `data/rule_vs_labels.json`.

## What is in the repository

| Path | What it is |
| --- | --- |
| `proposal.pdf` | The 12-page ITC 2023 proposal, on the competition's own template |
| `sentiment/feeds.py` | The eight feeds |
| `sentiment/collect.py` | RSS fetch and parse |
| `sentiment/classify.py` | The keyword lists, the filter and the two-category rule |
| `sentiment/scoring.py` | VADER, used as-is |
| `sentiment/cli.py` | One run: collect, classify, score, write the corpus and the labelling sample |
| `scripts/make_sample.py`, `scripts/fill_labels.py` | The 60-row sample, and the hand labels on it |
| `scripts/evaluate.py` | Precision, recall and the disagreements |
| `scripts/make_figure.py` | The figure |
| `data/corpus.json`, `data/rule_vs_labels.json` | The run's output |

## Known limits

- **Headlines, not public opinion.** A news headline is an editor's summary, not what a person wrote. The proposal's subject is social-media opinion, and this build does not reach it.
- **A keyword rule, not a model.** The proposal plans machine learning; what is here is a rule with a measured precision of 0.55.
- **The hand labels are the author's own judgement.** They are published in full, with notes, so they can be argued with. A second labeller would move the precision figure.
- **One run, one day.** The corpus is whatever the feeds carried on 13 December 2026; the numbers will move with the news.
- **Two categories only**, as the proposal defines them. Anything that is neither politics nor military is dropped by the filter, and 108 of the 234 collected headlines were.
- No demo video: the run prints a table, and a recording of it would show numbers, not a system doing something visible.

## Author

Elsayed Elmandoh - NLP/LLM Engineer - [elsayedelmandoh.github.io](https://elsayedelmandoh.github.io/)
