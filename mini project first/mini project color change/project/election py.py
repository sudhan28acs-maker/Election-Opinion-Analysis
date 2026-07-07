import csv, os, re
from nltk.sentiment import SentimentIntensityAnalyzer
from nltk.corpus import stopwords

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix

from wordcloud import WordCloud

sia = SentimentIntensityAnalyzer()
stop_words = set(stopwords.words('english'))

MODI_FILE = "archive/modi_reviews.csv"
RAHUL_FILE = "archive/rahul_reviews.csv"

CANDIDATE_A = "Narendra Modi"
CANDIDATE_B = "Rahul Gandhi"


def clean_tweet(text):
    text = text.lower()
    text = re.sub(r"http\\S+|www\\S+", "", text)
    text = re.sub(r"@\\w+|#\\w+", "", text)
    text = re.sub(r"[^a-z\\s]", "", text)
    return text.strip()


def remove_stopwords(text):
    return " ".join([w for w in text.split() if w not in stop_words])


def load_csv(file, candidate):
    data = []
    if not os.path.exists(file): return data

    with open(file, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            t = row.get("Tweet", "")
            if t.strip():
                data.append((t, candidate))
    return data


def vader_label(text):
    score = sia.polarity_scores(text)['compound']
    if score >= 0.05: return "Positive"
    elif score <= -0.05: return "Negative"
    return "Neutral"


def generate_wordcloud(texts):
    text = " ".join(texts)
    wc = WordCloud().generate(text)
    wc.to_file("static/wordcloud.png")


def run_analysis():
    modi = load_csv(MODI_FILE, CANDIDATE_A)
    rahul = load_csv(RAHUL_FILE, CANDIDATE_B)

    data = modi + rahul

    texts, labels, candidates = [], [], []

    for tweet, cand in data:
        text = remove_stopwords(clean_tweet(tweet))
        label = vader_label(text)

        texts.append(text)
        labels.append(label)
        candidates.append(cand)

    generate_wordcloud(texts)

    # ML pipeline
    vectorizer = TfidfVectorizer()
    X = vectorizer.fit_transform(texts)

    X_train, X_test, y_train, y_test = train_test_split(X, labels, test_size=0.2)

    nb = MultinomialNB()
    lr = LogisticRegression(max_iter=200)

    nb.fit(X_train, y_train)
    lr.fit(X_train, y_train)

    y_pred = nb.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)
    cm = confusion_matrix(y_test, y_pred)

    acc_nb = accuracy_score(y_test, nb.predict(X_test))
    acc_lr = accuracy_score(y_test, lr.predict(X_test))

    predictions = nb.predict(X)

    def calc(candidate):
        pos = neg = neu = 0

        for i in range(len(predictions)):
            if candidates[i] == candidate:
                if predictions[i] == "Positive": pos += 1
                elif predictions[i] == "Negative": neg += 1
                else: neu += 1

        total = pos + neg + neu
        avg = (pos - neg) / total if total else 0
        return pos, neg, neu, avg

    pos_a, neg_a, neu_a, avg_a = calc(CANDIDATE_A)
    pos_b, neg_b, neu_b, avg_b = calc(CANDIDATE_B)

    winner = CANDIDATE_A if avg_a > avg_b else CANDIDATE_B

    return {
        "candidates": [CANDIDATE_A, CANDIDATE_B],
        "positive": [pos_a, pos_b],
        "negative": [neg_a, neg_b],
        "neutral": [neu_a, neu_b],
        "avg": [avg_a, avg_b],
        "winner": winner,
        "accuracy": accuracy,
        "confusion_matrix": cm.tolist(),
        "model_accuracy": {
            "Naive Bayes": acc_nb,
            "Logistic Regression": acc_lr
        }
    }