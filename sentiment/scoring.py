"""Sentiment, with VADER: a published lexicon and rule set for short text.

It is used as-is. No model is trained here, and nothing is fine-tuned: the point of the
run is to see what an off-the-shelf scorer says about the collected headlines, not to
claim a sentiment model.
"""
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

_analyser = SentimentIntensityAnalyzer()


def score(text):
    s = _analyser.polarity_scores(text)
    if s["compound"] >= 0.05:
        label = "positive"
    elif s["compound"] <= -0.05:
        label = "negative"
    else:
        label = "neutral"
    return {"compound": round(s["compound"], 3), "pos": round(s["pos"], 3),
            "neu": round(s["neu"], 3), "neg": round(s["neg"], 3), "label": label}
