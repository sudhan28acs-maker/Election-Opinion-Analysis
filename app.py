import csv
import os
import matplotlib
matplotlib.use('Agg') # Disable GUI for web server
import matplotlib.pyplot as plt
import numpy as np
from flask import Flask, render_template
import random

app = Flask(__name__)

@app.template_filter('number_format')
def number_format(value, precision=0):
    try:
        return "{:,.{}f}".format(float(value), precision).split('.')[0] if precision == 0 else "{:,.{}f}".format(float(value), precision)
    except (ValueError, TypeError):
        return value

# ============================================================
#   ONLINE ELECTION OPINION ANALYSIS USING TWITTER
#   Flask Web App Backend
# ============================================================

# ---------- Constants (Variables & Literals) ----------
MODI_FILE   = "archive/modi_reviews.csv"
RAHUL_FILE  = "archive/rahul_reviews.csv"

CANDIDATE_A  = "Narendra Modi"
CANDIDATE_B  = "Rahul Gandhi"

# Positive and negative keywords (lists)
positive_words = ["love", "great", "best", "happy", "brilliant",
                  "outstanding", "wonderful", "incredible", "thrilled",
                  "proud", "impressive", "honest", "bold", "refreshing",
                  "excit", "win", "good", "amazing", "wisdom", "support",
                  "patriot", "development", "vision", "leader", "champion",
                  "respect", "progress", "strong", "inspire", "hero"]

negative_words = ["terrible", "hate", "worst", "disgusted", "fail",
                  "corrupt", "bad", "lies", "broken", "miserable",
                  "disgust", "unhappy", "ignored", "chor", "scam", 
                  "fool", "coward", "danger", "murder", "terrorist",
                  "ruin", "stupid", "idiot", "fake", "weak"]

def load_tweets_from_csv(filename, candidate_name):
    tweets = []
    if not os.path.exists(filename):
        return tweets
    try:
        with open(filename, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                tweet_text = row.get("Tweet", "")
                if tweet_text and tweet_text.strip():
                    tweets.append({"original": tweet_text, "candidate": candidate_name})
    except Exception:
        pass
    return tweets

def clean_tweet(text):
    text = text.lower().strip()
    words = text.split()
    cleaned = []
    for word in words:
        if word.startswith("#") or word.startswith("@"):
            word = word[1:]
        cleaned.append(word)
    return " ".join(cleaned)

def get_sentiment(clean_text):
    words = clean_text.split()
    score = 0
    for word in words:
        if word in positive_words:
            score += 1
        elif word in negative_words:
            score -= 1
    if score > 0:
        return score, "Positive"
    elif score < 0:
        return score, "Negative"
    else:
        return score, "Neutral"

def count_sentiments(results, candidate):
    positive = negative = neutral = 0
    for r in results:
        if r["candidate"] == candidate:
            if r["sentiment"] == "Positive":
                positive += 1
            elif r["sentiment"] == "Negative":
                negative += 1
            else:
                neutral += 1
    return positive, negative, neutral

def find_winner(pos_a, neg_a, pos_b, neg_b):
    score_a = pos_a - neg_a
    score_b = pos_b - neg_b
    if score_a > score_b:
        return CANDIDATE_A, score_a, score_b
    elif score_b > score_a:
        return CANDIDATE_B, score_b, score_a
    else:
        return "Tie", score_a, score_b

def generate_graph(pos_scores, neu_scores, neg_scores):
    candidates = [CANDIDATE_A, CANDIDATE_B]
    x = np.arange(len(candidates))
    width = 0.25

    # Use a modern styling
    plt.style.use('dark_background')
    fig, ax = plt.subplots(figsize=(10, 6), facecolor='#0F172A')
    ax.set_facecolor('#1E293B')

    rects1 = ax.bar(x - width, pos_scores, width, label='Positive', color='#10B981', edgecolor='white', linewidth=1)
    rects2 = ax.bar(x, neu_scores, width, label='Neutral', color='#64748B', edgecolor='white', linewidth=1)
    rects3 = ax.bar(x + width, neg_scores, width, label='Negative', color='#EF4444', edgecolor='white', linewidth=1)

    ax.set_ylabel('Number of Tweets', color='white', fontsize=12)
    ax.set_title('Sentiment Analysis Comparison', color='white', fontsize=16, pad=20)
    ax.set_xticks(x)
    ax.set_xticklabels(candidates, color='white', fontsize=12)
    
    # Grid lines
    ax.yaxis.grid(True, linestyle='--', alpha=0.3)
    ax.set_axisbelow(True)
    
    # Legend
    legend = ax.legend(facecolor='#0F172A', edgecolor='white', fontsize=10)
    for text in legend.get_texts():
        text.set_color("white")

    # Add data labels
    def autolabel(rects):
        for rect in rects:
            height = rect.get_height()
            ax.annotate(f'{height}',
                        xy=(rect.get_x() + rect.get_width() / 2, height),
                        xytext=(0, 5), 
                        textcoords="offset points",
                        ha='center', va='bottom', color='white', fontweight='bold')

    autolabel(rects1)
    autolabel(rects2)
    autolabel(rects3)

    fig.tight_layout()
    graph_filename = "static/sentiment_chart.png"
    plt.savefig(graph_filename, dpi=300, bbox_inches='tight', transparent=True)
    plt.close()
    return graph_filename

@app.route('/')
def home():
    modi_tweets = load_tweets_from_csv(MODI_FILE, CANDIDATE_A)
    rahul_tweets = load_tweets_from_csv(RAHUL_FILE, CANDIDATE_B)
    raw_tweets = modi_tweets + rahul_tweets

    results = []
    for t in raw_tweets:
        clean_text = clean_tweet(t["original"])
        score, sentiment = get_sentiment(clean_text)
        results.append({
            "candidate": t["candidate"],
            "score": score,
            "sentiment": sentiment
        })

    pos_a, neg_a, neu_a = count_sentiments(results, CANDIDATE_A)
    pos_b, neg_b, neu_b = count_sentiments(results, CANDIDATE_B)

    # Winner prediction based on net score
    winner, w_score, l_score = find_winner(pos_a, neg_a, pos_b, neg_b)
    
    generate_graph([pos_a, pos_b], [neu_a, neu_b], [neg_a, neg_b])

    data = {
        "candidate_a": {
            "name": CANDIDATE_A,
            "positive": pos_a,
            "negative": neg_a,
            "neutral": neu_a,
            "net": pos_a - neg_a
        },
        "candidate_b": {
            "name": CANDIDATE_B,
            "positive": pos_b,
            "negative": neg_b,
            "neutral": neu_b,
            "net": pos_b - neg_b
        },
        "winner": winner,
        "w_score": w_score,
        "l_score": l_score,
        "total_analyzed": len(raw_tweets),
        "feed_tweets": []
    }
    
    # Generate random feed of tweets for the UI
    combined = list(zip(raw_tweets, results))
    random.shuffle(combined)
    for raw, res in combined[:50]:
        data["feed_tweets"].append({
            "text": raw["original"],
            "candidate": res["candidate"],
            "sentiment": res["sentiment"]
        })

    return render_template('index.html', data=data)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
