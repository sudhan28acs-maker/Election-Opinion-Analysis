# ============================================================
#   ONLINE ELECTION OPINION ANALYSIS USING TWITTER (BEGINNER)
#   Mini Project - Python (Simple Version)
# ============================================================

# ---------- Step 1: Constants (Variables & Literals) ----------
TWEET_FILE   = "tweets.txt"
CANDIDATE_A  = "Candidate A"
CANDIDATE_B  = "Candidate B"

# Positive and negative keywords (lists)
positive_words = ["love", "great", "best", "happy", "brilliant",
                  "outstanding", "wonderful", "incredible", "thrilled",
                  "proud", "impressive", "honest", "bold", "refreshing",
                  "excit", "win", "good", "amazing", "wisdom"]

negative_words = ["terrible", "hate", "worst", "disgusted", "fail",
                  "corrupt", "bad", "lies", "broken", "miserable",
                  "disgust", "unhappy", "ignored"]


# ---------- Step 2: Read tweets from file ----------
def load_tweets(filename):
    tweets = []
    try:
        file = open(filename, "r")
        lines = file.readlines()
        file.close()

        for line in lines:
            line = line.strip()
            if line == "":
                continue

            if "candidate a" in line.lower():
                candidate = CANDIDATE_A
            elif "candidate b" in line.lower():
                candidate = CANDIDATE_B
            else:
                candidate = "General"

            tweets.append({"original": line, "candidate": candidate})

    except FileNotFoundError:
        print("ERROR: File not found -", filename)

    return tweets


# ---------- Step 3: Clean a tweet ----------
def clean_tweet(text):
    text = text.lower().strip()
    words = text.split()
    cleaned = []
    for word in words:
        if word.startswith("#"):
            word = word[1:]   # remove '#' symbol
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
def save_report(lines, filename="analysis_report.txt"):
    try:
        f = open(filename, "w")
        for line in lines:
            f.write(line + "\n")
        f.close()
        print("\n[INFO] Report saved to:", filename)
    except IOError as e:
        print("ERROR: Could not save report -", e)


# ---------- Step 8: Main program ----------
def main():
    print("=" * 55)
    print("  ONLINE ELECTION OPINION ANALYSIS - BEGINNER VERSION")
    print("=" * 55)

    # Load tweets
    print("\n[1] Loading tweets from:", TWEET_FILE)
    raw_tweets = load_tweets(TWEET_FILE)
    if not raw_tweets:
        print("No tweets found. Exiting.")
        return
    print("    Tweets loaded:", len(raw_tweets))

    # Clean and analyse each tweet
    print("\n[2] Cleaning and analysing tweets...")
    results = []
    for t in raw_tweets:
        clean_text = clean_tweet(t["original"])
        score, sentiment = get_sentiment(clean_text)
        results.append({
            "original" : t["original"],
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

    # Winner
    winner, w_score, l_score = find_winner(pos_a, neg_a, pos_b, neg_b)
    print("\n" + "=" * 55)
    print(f"  PREDICTED WINNER: {winner}  (Net: {w_score} vs {l_score})")
    print("=" * 55)
    report.append(f"\nWINNER: {winner}  (Net: {w_score} vs {l_score})")

    # Save report
    save_report(report, "analysis_report.txt")

    print("\n[INFO] Analysis complete!")


# ---------- Entry point ----------
if __name__ == "__main__":
    main()
