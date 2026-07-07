import csv
import os

# ============================================================
#   ONLINE ELECTION OPINION ANALYSIS USING TWITTER
#   Mini Project - Python (CSV Version)
# ============================================================

# ---------- Step 1: Constants (Variables & Literals) ----------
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


# ---------- Step 2: Read tweets from file ----------
def load_tweets_from_csv(filename, candidate_name):
    tweets = []
    if not os.path.exists(filename):
        print(f"ERROR: File not found - {filename}")
        return tweets
        
    try:
        # Using utf-8 encoding to avoid UnicodeDecodeError on special characters
        with open(filename, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                tweet_text = row.get("Tweet", "")
                if tweet_text and tweet_text.strip():
                    tweets.append({"original": tweet_text, "candidate": candidate_name})
    except Exception as e:
        print(f"ERROR: Could not read file - {filename} | error: {e}")

    return tweets


# ---------- Step 3: Clean a tweet ----------
def clean_tweet(text):
    text = text.lower().strip()
    words = text.split()
    cleaned = []
    for word in words:
        # Remove '#' or '@' symbols for better keyword matching
        if word.startswith("#") or word.startswith("@"):
            word = word[1:]
        cleaned.append(word)
    return " ".join(cleaned)


# ---------- Step 4: Get sentiment of one tweet ----------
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


# ---------- Step 5: Count sentiments per candidate ----------
def count_sentiments(results, candidate):
    positive = 0
    negative = 0
    neutral  = 0
    for r in results:
        if r["candidate"] == candidate:
            if r["sentiment"] == "Positive":
                positive += 1
            elif r["sentiment"] == "Negative":
                negative += 1
            else:
                neutral += 1
    return positive, negative, neutral


# ---------- Step 6: Decide winner ----------
def find_winner(pos_a, neg_a, pos_b, neg_b):
    score_a = pos_a - neg_a
    score_b = pos_b - neg_b

    if score_a > score_b:
        return CANDIDATE_A, score_a, score_b
    elif score_b > score_a:
        return CANDIDATE_B, score_b, score_a
    else:
        return "Tie", score_a, score_b


# ---------- Step 7: Save report to file ----------
def save_report(lines, filename="election_analysis_report.txt"):
    try:
        with open(filename, "w", encoding="utf-8") as f:
            for line in lines:
                f.write(line + "\n")
        print("\n[INFO] Report saved to:", filename)
    except IOError as e:
        print("ERROR: Could not save report -", e)


# ---------- Step 8: Main program ----------
def main():
    print("=" * 55)
    print("  ONLINE ELECTION OPINION ANALYSIS (CSV DATA)")
    print("=" * 55)

    # Load tweets
    print(f"\n[1] Loading '{CANDIDATE_A}' tweets from: {MODI_FILE}")
    modi_tweets = load_tweets_from_csv(MODI_FILE, CANDIDATE_A)
    
    print(f"[1] Loading '{CANDIDATE_B}' tweets from: {RAHUL_FILE}")
    rahul_tweets = load_tweets_from_csv(RAHUL_FILE, CANDIDATE_B)
    
    raw_tweets = modi_tweets + rahul_tweets
    
    if not raw_tweets:
        print("No tweets found. Exiting.")
        return
    print(f"    Total Tweets loaded: {len(raw_tweets)}")

    # Clean and analyse each tweet
    print("\n[2] Cleaning and analysing tweets (this might take a moment)...")
    results = []
    for t in raw_tweets:
        # We don't need to keep the original tweet in memory for the final report, 
        # which saves memory for large datasets.
        clean_text = clean_tweet(t["original"])
        score, sentiment = get_sentiment(clean_text)
        results.append({
            "candidate": t["candidate"],
            "score"    : score,
            "sentiment": sentiment
        })
    print("    Done. Analysed:", len(results), "tweets")

    # Count sentiments
    pos_a, neg_a, neu_a = count_sentiments(results, CANDIDATE_A)
    pos_b, neg_b, neu_b = count_sentiments(results, CANDIDATE_B)

    # Print report
    report = []
    print("\n" + "=" * 55)
    print("  ANALYSIS REPORT")
    print("=" * 55)

    for name, pos, neg, neu in [
        (CANDIDATE_A, pos_a, neg_a, neu_a),
        (CANDIDATE_B, pos_b, neg_b, neu_b)
    ]:
        net = pos - neg
        print(f"\n  --- {name} ---")
        print(f"    Positive Tweets : {pos}")
        print(f"    Negative Tweets : {neg}")
        print(f"    Neutral  Tweets : {neu}")
        print(f"    Net Score       : {net}")

        report.append(f"\n--- {name} ---")
        report.append(f"Positive: {pos}  Negative: {neg}  Neutral: {neu}")
        report.append(f"Net Score: {net}")

    # Winner prediction based on net score
    winner, w_score, l_score = find_winner(pos_a, neg_a, pos_b, neg_b)
    
    print("\n" + "=" * 55)
    if winner == "Tie":
        print(f"  PREDICTION: It's a Tie! (Net Score: {w_score})")
        report.append(f"\nPREDICTION: It's a Tie! (Net Score: {w_score})")
    else:
        print(f"  PREDICTED WINNER: {winner}  (Net: {w_score} vs {l_score})")
        report.append(f"\nPREDICTED WINNER: {winner}  (Net: {w_score} vs {l_score})")
    print("=" * 55)

    # Save report
    save_report(report, "election_analysis_report.txt")

    print("\n[INFO] Analysis complete! You can open 'election_analysis_report.txt' to view the summary.")
    
    # ---------- Plotting the graph ----------
    print("\n[3] Generating and saving sentiment comparison graph...")
    try:
        import matplotlib.pyplot as plt
        import numpy as np

        candidates = [CANDIDATE_A, CANDIDATE_B]
        pos_scores = [pos_a, pos_b]
        neg_scores = [neg_a, neg_b]
        neu_scores = [neu_a, neu_b]

        x = np.arange(len(candidates))
        width = 0.25

        fig, ax = plt.subplots(figsize=(10, 6))

        rects1 = ax.bar(x - width, pos_scores, width, label='Positive', color='green')
        rects2 = ax.bar(x, neu_scores, width, label='Neutral', color='gray')
        rects3 = ax.bar(x + width, neg_scores, width, label='Negative', color='red')

        ax.set_ylabel('Number of Tweets')
        ax.set_title('Sentiment Analysis Comparison by Candidate')
        ax.set_xticks(x)
        ax.set_xticklabels(candidates)
        ax.legend()

        # Add data labels on top of the bars
        def autolabel(rects):
            for rect in rects:
                height = rect.get_height()
                ax.annotate(f'{height}',
                            xy=(rect.get_x() + rect.get_width() / 2, height),
                            xytext=(0, 3),  # 3 points vertical offset
                            textcoords="offset points",
                            ha='center', va='bottom')

        autolabel(rects1)
        autolabel(rects2)
        autolabel(rects3)

        fig.tight_layout()
        
        graph_filename = "election_analysis_graph.png"
        plt.savefig(graph_filename)
        print(f"    Graph saved successfully as '{graph_filename}'")
    except ImportError:
        print("    [WARNING] 'matplotlib' is required to plot graphs. Install it using 'pip install matplotlib'.")
    except Exception as e:
        print(f"    [ERROR] Failed to generate graph: {e}")


# ---------- Entry point ----------
if __name__ == "__main__":
    main()
