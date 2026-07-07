# ============================================================
#   ONLINE ELECTION OPINION ANALYSIS USING TWITTER (MOCK)
#   Mini Project - Python
#   Topics Covered:
#     Unit I  : Python basics - I/O, operators, conditions,
#               loops, strings, file handling
#     Unit II : Lists, Tuples, Dictionaries, Sets
#     Unit III: Functions, Lambda, Recursion, OOP,
#               Encapsulation, Inheritance, Polymorphism,
#               Abstraction, Exception Handling
# ============================================================

# -------------------------------------------------------
# UNIT I  : Python Basics - Variables, Expressions,
#           Literals, Comments, I/O Statements,
#           Operators (arithmetic, relational, logical,
#           assignment, bitwise, identity, membership),
#           Conditional statements, Iteration,
#           String operations, File handling
# -------------------------------------------------------

# --- Identifiers and Keywords demonstration ---
# 'total_tweets', 'positive_count' etc. are identifiers
# 'if', 'for', 'while', 'class', 'def', 'and', 'or',
# 'not', 'in', 'is', 'True','False','None' are keywords

# --- Variables and Literals ---
TWEET_FILE      = "tweets.txt"          # string literal
CANDIDATE_A     = "Candidate A"         # string literal
CANDIDATE_B     = "Candidate B"         # string literal
MAX_DISPLAY     = 5                     # integer literal
CONFIDENCE_BASE = 100.0                 # float literal
ANALYSIS_ACTIVE = True                  # boolean literal

# -------------------------------------------------------
# UNIT III: Abstract Base class (Abstraction)
# -------------------------------------------------------
class Analyzer:
    """Abstract base class for any opinion analyzer."""

    def analyze(self, text):
        raise NotImplementedError("Subclasses must implement analyze()")

    def report(self):
        raise NotImplementedError("Subclasses must implement report()")


# -------------------------------------------------------
# UNIT III: TweetCleaner class (Encapsulation + Methods)
# -------------------------------------------------------
class TweetCleaner:
    """
    Encapsulates text pre-processing utilities.
    Demonstrates: class, object, attributes, methods,
    constructors, encapsulation.
    """

    def __init__(self):
        # constructor - initialises private attribute
        self.__cleaned_count = 0        # private attribute (name mangling)

    def clean(self, text):
        """Lowercase, strip whitespace, remove hashtags symbol."""
        # String operations: indexing, slicing, concatenation, lower, strip
        text = text.lower().strip()     # lower + strip
        words = text.split()            # split into list

        cleaned_words = []
        for word in words:
            if word.startswith("#"):    # membership check with startswith
                word = word[1:]         # slicing - remove '#'
            cleaned_words.append(word)

        self.__cleaned_count += 1       # assignment operator
        return " ".join(cleaned_words)  # string concatenation with join

    def get_cleaned_count(self):
        """Getter for private attribute (encapsulation)."""
        return self.__cleaned_count


# -------------------------------------------------------
# UNIT III: SentimentDictionary - Dictionary operations
# Demonstrates: dictionary, methods, operators
# -------------------------------------------------------
class SentimentDictionary:
    """
    Stores positive and negative keyword sets.
    Demonstrates: Unit II - Dictionaries, Sets,
                  Unit III - Class, attributes, methods.
    """

    def __init__(self):
        # --- UNIT II: Set operations ---
        self.positive_words = {
            "love", "great", "best", "happy", "brilliant",
            "outstanding", "wonderful", "incredible", "thrilled",
            "proud", "impressive", "honest", "bold", "refreshing",
            "excit", "win", "good", "amazing", "wisdom"
        }
        self.negative_words = {
            "terrible", "hate", "worst", "disgusted", "fail",
            "corrupt", "bad", "lies", "broken", "can't stand",
            "miserable", "disgust", "unhappy", "ignored", "broken"
        }

        # --- UNIT II: Dictionary ---
        self.sentiment_scores = {
            "positive": 1,
            "negative": -1,
            "neutral":  0
        }

    def union_all_keywords(self):
        """Demonstrates SET UNION operation."""
        return self.positive_words | self.negative_words   # union

    def common_keywords(self):
        """Demonstrates SET INTERSECTION operation."""
        return self.positive_words & self.negative_words   # intersect

    def positive_only(self):
        """Demonstrates SET DIFFERENCE operation."""
        return self.positive_words - self.negative_words   # difference


# -------------------------------------------------------
# UNIT III: SentimentAnalyzer
#   Inherits Analyzer (Inheritance + Polymorphism)
#   Encapsulates tweet scoring logic
# -------------------------------------------------------
class SentimentAnalyzer(Analyzer):
    """
    Concrete analyzer that overrides abstract methods.
    Demonstrates Inheritance, Polymorphism, Encapsulation.
    """

    def __init__(self, sentiment_dict):
        # constructor
        self.__sd      = sentiment_dict   # encapsulated dependency
        self.__results = []               # private list of result dicts

    # --- Recursive function (Unit III) ---
    def _recursive_score(self, words, index, score):
        """
        Recursively compute sentiment score word by word.
        Demonstrates: Recursive function, base case, recursion step.
        """
        # Base case
        if index == len(words):
            return score

        word = words[index]

        # Arithmetic + membership operators
        if word in self.__sd.positive_words:
            score += self.__sd.sentiment_scores["positive"]   # arithmetic
        elif word in self.__sd.negative_words:
            score += self.__sd.sentiment_scores["negative"]   # arithmetic

        # Recursion step
        return self._recursive_score(words, index + 1, score)

    # --- Lambda function (Unit III) ---
    classify = staticmethod(
        lambda score: "Positive" if score > 0 else (
            "Negative" if score < 0 else "Neutral"
        )
    )

    def analyze(self, text):
        """
        Overrides abstract analyze().
        Demonstrates polymorphism.
        """
        words  = text.split()
        score  = self._recursive_score(words, 0, 0)   # recursive call
        label  = SentimentAnalyzer.classify(score)     # lambda call
        return score, label

    def bulk_analyze(self, tweets_list):
        """
        Analyze a list of tweets.
        Demonstrates: list operations, loops, conditions,
                      dictionary creation, append.
        """
        for tweet in tweets_list:            # for loop (Unit I)
            score, label = self.analyze(tweet["clean_text"])
            result = {                       # dictionary (Unit II)
                "original" : tweet["original"],
                "clean"    : tweet["clean_text"],
                "score"    : score,
                "sentiment": label,
                "candidate": tweet["candidate"]
            }
            self.__results.append(result)   # list append (Unit II)
        return self.__results

    def report(self):
        """Overrides abstract report(). Returns result list."""
        return self.__results


# -------------------------------------------------------
# UNIT III: ResultAggregator - Dictionary + Tuple usage
# -------------------------------------------------------
class ResultAggregator:
    """
    Aggregates analysis results.
    Demonstrates: Dictionaries, Tuples, List operations,
                  Functions, Encapsulation.
    """

    def __init__(self, results):
        self.__results = results

    def _count_sentiments(self, candidate):
        """Count positive/negative/neutral for a candidate."""
        # --- UNIT II: Dictionary operations ---
        counts = {"Positive": 0, "Negative": 0, "Neutral": 0}
        for r in self.__results:
            if r["candidate"] == candidate:
                counts[r["sentiment"]] += 1    # arithmetic operator
        return counts

    def overall_stats(self):
        """
        Returns a tuple of (candidate_a_stats, candidate_b_stats).
        Demonstrates: Tuple (Unit II).
        """
        stats_a = self._count_sentiments(CANDIDATE_A)
        stats_b = self._count_sentiments(CANDIDATE_B)
        # --- UNIT II: Tuple ---
        return (CANDIDATE_A, stats_a), (CANDIDATE_B, stats_b)

    def top_tweets(self, candidate, n=MAX_DISPLAY):
        """
        Return top-N most positive tweets for a candidate.
        Demonstrates: list slicing, sorting, lambda.
        """
        filtered = [r for r in self.__results
                    if r["candidate"] == candidate]     # list comprehension
        # sort with lambda key
        filtered.sort(key=lambda x: x["score"], reverse=True)
        return filtered[:n]     # slicing (Unit I)

    def winner(self):
        """Determine the likely winner using opinion analysis."""
        (name_a, stats_a), (name_b, stats_b) = self.overall_stats()

        # Arithmetic and relational operators (Unit I)
        score_a = stats_a["Positive"] - stats_a["Negative"]
        score_b = stats_b["Positive"] - stats_b["Negative"]

        # Logical and relational operators (Unit I)
        if score_a > score_b:
            return name_a, score_a, score_b
        elif score_b > score_a:
            return name_b, score_b, score_a
        else:
            return "Tie", score_a, score_b


# -------------------------------------------------------
# UNIT I: File Handling - open, read, close, write, delete
# -------------------------------------------------------
def load_tweets_from_file(filename):
    """
    Reads tweets from a text file.
    Demonstrates: File handling - open, read, close,
                  String operations, Exception handling (Unit III).
    """
    tweets = []     # list (Unit II)
    try:
        file_obj = open(filename, "r")      # open file for reading
        raw_lines = file_obj.readlines()    # read all lines
        file_obj.close()                    # close file

        for line in raw_lines:              # for loop (Unit I)
            line = line.strip()             # string strip
            if line == "":                  # condition (Unit I)
                continue                   # skip blank lines

            # Identify candidate using 'in' membership operator (Unit I)
            if "candidate a" in line.lower():
                candidate = CANDIDATE_A
            elif "candidate b" in line.lower():
                candidate = CANDIDATE_B
            else:
                candidate = "General"

            tweets.append({             # dict (Unit II) + list append
                "original" : line,
                "candidate": candidate
            })

    except FileNotFoundError:           # exception handling (Unit III)
        print("[ERROR] Tweet file not found:", filename)
    except IOError as e:
        print("[ERROR] I/O error while reading file:", e)

    return tweets


def save_report_to_file(report_lines, filename="analysis_report.txt"):
    """
    Writes the analysis report to a text file.
    Demonstrates: File handling - open for write (Unit I).
    """
    try:
        out = open(filename, "w")       # open for writing
        for line in report_lines:
            out.write(line + "\n")      # write each line
        out.close()                     # close file
        print("\n[INFO] Report saved to:", filename)
    except IOError as e:
        print("[ERROR] Could not write report:", e)


# -------------------------------------------------------
# UNIT I: Operators demonstration function
# -------------------------------------------------------
def demonstrate_operators(total, positive, negative):
    """
    Explicitly demonstrates all operator types required by syllabus.
    """
    print("\n" + "=" * 60)
    print("  OPERATOR DEMONSTRATIONS (Unit I)")
    print("=" * 60)

    # Arithmetic operators
    neutral = total - positive - negative
    average = total / MAX_DISPLAY if MAX_DISPLAY != 0 else 0
    print(f"  Arithmetic  : total={total}, pos={positive}, neg={negative}")
    print(f"                neutral = total - pos - neg = {neutral}")
    print(f"                average / MAX_DISPLAY = {average:.2f}")

    # Relational operators
    print(f"\n  Relational  : positive > negative ? {positive > negative}")
    print(f"                positive == negative ? {positive == negative}")
    print(f"                neutral  != 0        ? {neutral != 0}")

    # Logical operators
    strong_positive = positive > 5 and negative < 5
    either_active   = positive > 0 or negative > 0
    not_neutral     = not (neutral == total)
    print(f"\n  Logical     : strong_positive (and)  = {strong_positive}")
    print(f"                either_active   (or)   = {either_active}")
    print(f"                not_neutral     (not)  = {not_neutral}")

    # Assignment operators
    x = total
    x += 10
    x -= 5
    x *= 2
    x //= 3
    print(f"\n  Assignment  : x after +=10, -=5, *=2, //=3 => {x}")

    # Bitwise operators
    a = 0b1010   # 10
    b = 0b1100   # 12
    print(f"\n  Bitwise     : a=10, b=12")
    print(f"                a & b (AND)  = {a & b}")
    print(f"                a | b (OR)   = {a | b}")
    print(f"                a ^ b (XOR)  = {a ^ b}")
    print(f"                ~a    (NOT)  = {~a}")
    print(f"                a<<1  (LEFT) = {a<<1}")
    print(f"                b>>1  (RIGHT)= {b>>1}")

    # Identity operators
    list1 = [1, 2, 3]
    list2 = list1          # same object
    list3 = [1, 2, 3]      # different object, same value
    print(f"\n  Identity    : list1 is list2 (same obj) = {list1 is list2}")
    print(f"                list1 is list3 (diff obj) = {list1 is list3}")
    print(f"                list1 is not list3        = {list1 is not list3}")

    # Membership operators
    sample = ["Positive", "Negative", "Neutral"]
    print(f"\n  Membership  : 'Positive' in sample  = {'Positive' in sample}")
    print(f"                'Unknown' not in sample = {'Unknown' not in sample}")


# -------------------------------------------------------
# UNIT I: String operations demonstration
# -------------------------------------------------------
def demonstrate_strings():
    """
    Demonstrates string indexing, slicing, concatenation.
    """
    print("\n" + "=" * 60)
    print("  STRING OPERATIONS (Unit I)")
    print("=" * 60)
    tweet = "Candidate A is the best choice! #Election"
    print(f"  Original    : {tweet}")
    print(f"  Indexing    : tweet[0] = {tweet[0]!r}")
    print(f"                tweet[-1]= {tweet[-1]!r}")
    print(f"  Slicing     : tweet[0:11] = {tweet[0:11]!r}")
    print(f"                tweet[12:]  = {tweet[12:]!r}")
    print(f"  Concatenation: 'Analysis: ' + tweet[:11] = "
          + 'Analysis: ' + tweet[:11])
    print(f"  .upper()    : {tweet.upper()}")
    print(f"  .lower()    : {tweet.lower()}")
    print(f"  .split()    : {tweet.split()[:4]} ...")
    print(f"  len()       : {len(tweet)}")


# -------------------------------------------------------
# UNIT II: Data structures demonstration
# -------------------------------------------------------
def demonstrate_data_structures(sd):
    """
    Demonstrates List, Tuple, Dictionary, Set explicitly.
    """
    print("\n" + "=" * 60)
    print("  PYTHON DATA STRUCTURES (Unit II)")
    print("=" * 60)

    # --- List ---
    print("\n  [LIST]")
    sample_list = ["tweet1", "tweet2", "tweet3", "tweet4"]
    print(f"  Original list : {sample_list}")
    sample_list.append("tweet5")            # append
    print(f"  After append  : {sample_list}")
    sample_list[0] = "updated_tweet1"       # update (mutable)
    print(f"  After update  : {sample_list}")
    print(f"  Sliced [1:3]  : {sample_list[1:3]}")
    clone = sample_list[:]                  # cloning
    alias = sample_list                     # aliasing
    print(f"  Clone (is same?)  : {clone is sample_list}")
    print(f"  Alias (is same?)  : {alias is sample_list}")

    # --- Tuple ---
    print("\n  [TUPLE]")
    candidates = (CANDIDATE_A, CANDIDATE_B)  # tuple literal
    print(f"  Candidates tuple : {candidates}")
    print(f"  Access [0]       : {candidates[0]}")
    # Tuples are immutable - demonstrate
    try:
        candidates[0] = "X"   # this will raise TypeError
    except TypeError as e:
        print(f"  Immutability     : TypeError caught - {e}")

    # --- Dictionary ---
    print("\n  [DICTIONARY]")
    vote_count = {"Candidate A": 0, "Candidate B": 0}
    vote_count["Candidate A"] += 15         # update value
    vote_count["Candidate B"] += 12
    vote_count["Independent"] = 3           # add new key
    print(f"  Vote count dict  : {vote_count}")
    print(f"  Keys             : {list(vote_count.keys())}")
    print(f"  Values           : {list(vote_count.values())}")
    print(f"  Items            : {list(vote_count.items())}")
    del vote_count["Independent"]           # delete key
    print(f"  After del key    : {vote_count}")

    # --- Set ---
    print("\n  [SET]")
    pos_words = sd.positive_words
    neg_words = sd.negative_words
    union_set  = sd.union_all_keywords()
    inter_set  = sd.common_keywords()
    diff_set   = sd.positive_only()
    print(f"  Positive words (sample): {list(pos_words)[:5]}")
    print(f"  Negative words (sample): {list(neg_words)[:5]}")
    print(f"  Union  (sample)        : {list(union_set)[:5]}")
    print(f"  Intersection           : {inter_set}")
    print(f"  Difference (pos-neg)   : {list(diff_set)[:5]}")


# -------------------------------------------------------
# UNIT I: Iteration demonstrations (while, while-else)
# -------------------------------------------------------
def demonstrate_iterations(tweets_list):
    """
    Demonstrates for loop, while loop, while-else.
    """
    print("\n" + "=" * 60)
    print("  ITERATION (Unit I) - for / while / while-else")
    print("=" * 60)

    # --- for loop ---
    print("\n  [FOR LOOP] First 3 tweets:")
    for i in range(3):                          # for with range
        if i < len(tweets_list):
            print(f"    [{i+1}] {tweets_list[i]['original'][:60]}...")

    # --- while loop ---
    print("\n  [WHILE LOOP] Count tweets with 'candidate a':")
    count = 0
    idx   = 0
    while idx < len(tweets_list):               # while loop
        if "candidate a" in tweets_list[idx]["original"].lower():
            count += 1                          # arithmetic + assignment
        idx += 1
    print(f"    Candidate A mentions: {count}")

    # --- while-else ---
    print("\n  [WHILE-ELSE] Search for first negative tweet:")
    i = 0
    while i < len(tweets_list):
        tweet = tweets_list[i]["original"].lower()
        if any(w in tweet for w in ["hate", "terrible", "worst", "fail"]):
            print(f"    Found at index {i}: {tweets_list[i]['original'][:60]}")
            break
        i += 1
    else:
        print("    No negative tweets found!")


# -------------------------------------------------------
# UNIT I: Conditional statements demo
# -------------------------------------------------------
def classify_confidence(score, total):
    """
    Demonstrates if, elif, else.
    score is the net sentiment score, total is tweet count.
    """
    if total == 0:
        return "No data"
    percentage = (score / total) * CONFIDENCE_BASE   # arithmetic

    if percentage >= 60:          # if statement
        return "High confidence win"
    elif percentage >= 30:        # elif
        return "Moderate lead"
    elif percentage >= 0:         # elif
        return "Tight race"
    else:                         # else
        return "Trailing"


# -------------------------------------------------------
# MAIN PROGRAM
# -------------------------------------------------------
def main():
    """Main driver function."""

    print("=" * 60)
    print("  ONLINE ELECTION OPINION ANALYSIS USING TWITTER")
    print("  Mini Project | Python")
    print("=" * 60)

    # ---- UNIT I: File Handling - Read ----
    print("\n[1] Loading tweets from file:", TWEET_FILE)
    raw_tweets = load_tweets_from_file(TWEET_FILE)

    if not raw_tweets:
        print("[FATAL] No tweets loaded. Exiting.")
        return

    print(f"    Total tweets loaded: {len(raw_tweets)}")

    # ---- UNIT III: Objects (create instances) ----
    cleaner   = TweetCleaner()          # TweetCleaner object
    sd        = SentimentDictionary()   # SentimentDictionary object
    analyzer  = SentimentAnalyzer(sd)   # SentimentAnalyzer object (Inheritance)

    # ---- UNIT I: String operations + Loops (cleaning) ----
    print("\n[2] Cleaning tweets...")
    cleaned_tweets = []
    for t in raw_tweets:
        clean_text = cleaner.clean(t["original"])   # method call
        t["clean_text"] = clean_text
        cleaned_tweets.append(t)

    print(f"    Total cleaned: {cleaner.get_cleaned_count()}")

    # ---- UNIT III: Polymorphism - calling overridden analyze() ----
    print("\n[3] Analysing sentiment (using recursive scoring + lambda)...")
    results = analyzer.bulk_analyze(cleaned_tweets)
    print(f"    Done. {len(results)} tweets analysed.")

    # ---- UNIT II: Dictionary operations + Aggregation ----
    aggregator = ResultAggregator(results)
    (name_a, stats_a), (name_b, stats_b) = aggregator.overall_stats()

    total_a = sum(stats_a.values())     # dict values, sum
    total_b = sum(stats_b.values())

    # ---- UNIT I: Operator demonstrations ----
    total_positive = stats_a["Positive"] + stats_b["Positive"]
    total_negative = stats_a["Negative"] + stats_b["Negative"]
    demonstrate_operators(len(results), total_positive, total_negative)
    demonstrate_strings()
    demonstrate_data_structures(sd)
    demonstrate_iterations(raw_tweets)

    # ---- ANALYSIS REPORT ----
    report_lines = []
    report_lines.append("=" * 60)
    report_lines.append("  ELECTION OPINION ANALYSIS REPORT")
    report_lines.append("=" * 60)
    report_lines.append(f"\nTotal Tweets Analysed : {len(results)}")

    print("\n" + "=" * 60)
    print("  ELECTION OPINION ANALYSIS REPORT")
    print("=" * 60)
    print(f"\n  Total Tweets Analysed : {len(results)}")

    for name, stats, total in [
        (name_a, stats_a, total_a),
        (name_b, stats_b, total_b)
    ]:
        net_score  = stats["Positive"] - stats["Negative"]
        confidence = classify_confidence(net_score, total)   # if/elif/else

        header = f"\n  --- {name} ---"
        print(header)
        report_lines.append(header)

        lines = [
            f"    Positive Tweets : {stats['Positive']}",
            f"    Negative Tweets : {stats['Negative']}",
            f"    Neutral  Tweets : {stats['Neutral']}",
            f"    Net Score       : {net_score}",
            f"    Confidence      : {confidence}",
        ]
        for l in lines:
            print(l)
            report_lines.append(l)

        # Top tweets
        top = aggregator.top_tweets(name, n=3)
        print(f"\n    [Top 3 Positive Tweets for {name}]")
        report_lines.append(f"\n    [Top 3 Positive Tweets for {name}]")
        for i, r in enumerate(top, 1):
            snippet = r["original"][:70] + ("..." if len(r["original"]) > 70 else "")
            print(f"      {i}. [{r['sentiment']}|score:{r['score']}] {snippet}")
            report_lines.append(f"      {i}. [{r['sentiment']}|score:{r['score']}] {snippet}")

    # ---- Winner ----
    winner_name, w_score, l_score = aggregator.winner()
    print("\n" + "=" * 60)
    win_line = f"  PREDICTED WINNER: {winner_name}  (Net: {w_score} vs {l_score})"
    print(win_line)
    print("=" * 60)
    report_lines.append("\n" + "=" * 60)
    report_lines.append(win_line)
    report_lines.append("=" * 60)

    # ---- Bitwise score display ----
    print(f"\n  [Bitwise demo] winner_score in binary: {bin(max(w_score,1))}")

    # ---- UNIT I: File Handling - Write report ----
    save_report_to_file(report_lines, "analysis_report.txt")

    # ---- UNIT I: while-else final message ----
    retry = 1
    while retry <= 1:
        print("\n[INFO] Analysis Complete!")
        retry += 1
    else:
        print("[INFO] Program exiting gracefully.")


# -------------------------------------------------------
# Entry point
# -------------------------------------------------------
if __name__ == "__main__":
    main()
