# election_prediction.py
# Algorithm: NLTK VADER (Valence Aware Dictionary and sEntiment Reasoner)

import csv
import os
import re
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
from nltk.corpus import stopwords

# Download required NLTK data
nltk.download('vader_lexicon', quiet=True)
nltk.download('stopwords', quiet=True)

sia = SentimentIntensityAnalyzer()
stop_words = set(stopwords.words('english'))

MODI_FILE  = "archive/modi_reviews.csv"
RAHUL_FILE = "archive/rahul_reviews.csv"

CANDIDATE_A = "Narendra Modi"
CANDIDATE_B = "Rahul Gandhi"


# ── Text Preprocessing ──────────────────────────────────────────────────────

def clean_tweet(text):
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", "", text)   # remove URLs
    text = re.sub(r"@\w+|#\w+", "", text)         # remove mentions & hashtags
    text = re.sub(r"[^a-z\s!?]", "", text)        # keep letters + sentiment punctuation
    return text.strip()


def remove_stopwords(text):
    return " ".join([w for w in text.split() if w not in stop_words])


# ── CSV Loader ───────────────────────────────────────────────────────────────

def load_csv(filepath, candidate):
    """
    Load tweets from a Kaggle CSV file.
    Auto-detects the tweet column (Tweet / text / content / review).
    """
    tweets = []
    if not os.path.exists(filepath):
        print(f"[WARNING] File not found: {filepath}")
        return tweets

    with open(filepath, encoding="utf-8", errors="ignore") as f:
        reader = csv.DictReader(f)
        headers = [h.lower() for h in reader.fieldnames or []]
        # Find the right column
        col = next(
            (h for h in headers if h in ("tweet", "text", "content", "review")),
            headers[0] if headers else None
        )
        for row in reader:
            raw_key = next((k for k in row if k.lower() == col), None)
            t = row.get(raw_key, "").strip() if raw_key else ""
            if t:
                tweets.append((t, candidate))

    print(f"[INFO] Loaded {len(tweets)} tweets for {candidate}")
    return tweets


# ── VADER Sentiment Label ─────────────────────────────────────────────────────
# Algorithm: NLTK VADER
#
# VADER assigns a compound score in [-1.0, +1.0]:
#   compound >= +0.05  →  Positive
#   compound <= -0.05  →  Negative
#   otherwise          →  Neutral
#
# It uses:
#   • A sentiment lexicon with 7,500+ words
#   • Heuristic rules: booster words, negation, punctuation (!, ?), ALL CAPS
#   • No training required — rule-based, works great on short social media text

def vader_label(text):
    score = sia.polarity_scores(text)["compound"]
    if score >= 0.05:
        return "Positive", score
    elif score <= -0.05:
        return "Negative", score
    return "Neutral", score


# ── Main Analysis ─────────────────────────────────────────────────────────────

def run_analysis():
    # Load data from both CSV files
    modi_data  = load_csv(MODI_FILE,  CANDIDATE_A)
    rahul_data = load_csv(RAHUL_FILE, CANDIDATE_B)
    all_data   = modi_data + rahul_data

    if not all_data:
        return {"error": "No data found. Check your CSV file paths."}

    texts      = []
    labels     = []
    compounds  = []
    candidates = []

    for raw_tweet, candidate in all_data:
        cleaned = remove_stopwords(clean_tweet(raw_tweet))
        label, compound = vader_label(cleaned)

        texts.append(cleaned)
        labels.append(label)
        compounds.append(compound)
        candidates.append(candidate)

    # ── Per-candidate statistics ──────────────────────────────────────────────

    def calc_stats(candidate):
        pos = neg = neu = 0
        total_compound = 0.0
        indices = [i for i, c in enumerate(candidates) if c == candidate]

        for i in indices:
            if labels[i] == "Positive":
                pos += 1
            elif labels[i] == "Negative":
                neg += 1
            else:
                neu += 1
            total_compound += compounds[i]

        total = pos + neg + neu
        net_score  = (pos - neg) / total if total else 0.0
        avg_compound = total_compound / total if total else 0.0
        return pos, neg, neu, total, net_score, avg_compound

    pos_a, neg_a, neu_a, total_a, net_a, avg_a = calc_stats(CANDIDATE_A)
    pos_b, neg_b, neu_b, total_b, net_b, avg_b = calc_stats(CANDIDATE_B)

    winner = CANDIDATE_A if avg_a > avg_b else CANDIDATE_B

    # ── Return results dict (consumed by Flask /analyze route) ────────────────
    return {
        "candidates":   [CANDIDATE_A, CANDIDATE_B],
        "positive":     [pos_a, pos_b],
        "negative":     [neg_a, neg_b],
        "neutral":      [neu_a, neu_b],
        "total":        [total_a, total_b],
        "net_score":    [round(net_a, 4), round(net_b, 4)],
        "avg_compound": [round(avg_a, 4), round(avg_b, 4)],
        "winner":       winner,
        "algorithm":    "NLTK VADER Sentiment Analyser",
        "total_tweets": len(all_data),
    }


if __name__ == "__main__":
    results = run_analysis()
    print("\n===== ELECTION OPINION ANALYSIS RESULTS =====")
    print(f"Algorithm  : {results.get('algorithm')}")
    print(f"Total Tweets: {results.get('total_tweets')}")
    for i, cand in enumerate(results["candidates"]):
        print(f"\n  {cand}")
        print(f"    Positive  : {results['positive'][i]}")
        print(f"    Negative  : {results['negative'][i]}")
        print(f"    Neutral   : {results['neutral'][i]}")
        print(f"    Net Score : {results['net_score'][i]}")
        print(f"    Avg VADER : {results['avg_compound'][i]}")
    print(f"\n  Predicted Winner: {results['winner']}")
    print("=============================================")
python# app.py  (unchanged Flask server — shown here for completeness)

from flask import Flask, render_template, jsonify
from election_prediction import run_analysis

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze")
def analyze():
    return jsonify(run_analysis())

if __name__ == "__main__":
    app.run(debug=True)
