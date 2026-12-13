# Sentiment analysis of public opinion related to military operations and politics

The ITC 2023 proposal for a system that reads social media posts and sorts them into two categories, posts about politics that are not about military operations, and posts about both, then scores the sentiment of each to surface public opinion and potential threats.

The repository is the proposal. No code, no data, no results.

## What the proposal sets out

- **Problem:** the armed forces need to read public sentiment on military operations and political matters from social media.
- **Approach:** NLP for preprocessing and features, then machine learning to sort posts into Category 0 (politics only) and Category 1 (military operations and politics), then a sentiment pass over the classified posts.
- **Modules:** data collection, preprocessing, feature extraction, model training, sentiment analysis, threat identification, and visualisation and reporting.
- **Deliverable:** a software package with a user interface, aimed at government and military organisations and at companies serving the defence sector.
- **Team:** Elsayed Mohamed Elsayed Elmandoh, AbdElrahman Amer Hussien Amer Bishr and Norhan Farid Elsabahy Youssef Elnady, students in the Faculty of Artificial Intelligence at the Egyptian Russian University, with Prof. Dr. Saeed Hassan Ibrahim Saeed as advisor. Two member rows on the team page are left blank.

## What is in the repository

| File | What it is |
| --- | --- |
| `proposal.pdf` | The 12-page ITC 2023 proposal, on the competition's own template |

## What it actually did

The submitted proposal: 12 pages on the ISEIC/ADC 2023 template, with the problem, the two-category task, the seven modules, the impact, the novelty case, the deliverables, the team and one reference.

What it did not do: name a dataset, choose a model, define a metric, or produce any code, data or result. The expenses table is empty and two of the five member rows are blank.

## The figure

![Page 7 of the proposal, where the method is set out](docs/figures/proposal-page-7.jpg)

Page 7 of `proposal.pdf`, rendered from the file in this repository: the problem definition, the approach, and the seven modules in the proposal's own words. The figure is the document, not a result.

## Known limits

- No dataset is chosen, so there is nothing to measure yet. Sentiment on political and military topics also needs labelled data that is hard to collect and harder to publish, and the proposal does not say where it would come from.
- The novelty case is made against keyword-based classifiers. Nothing here tests it.
- The expenses table and two team rows are blank, so the budget side of the proposal is unfinished.
- No demo video, because there is nothing to run.

## Author

Elsayed Elmandoh - NLP/LLM Engineer - [elsayedelmandoh.github.io](https://elsayedelmandoh.github.io/)
