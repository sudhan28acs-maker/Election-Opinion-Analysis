# ==========================================
# Online Election Opinion Analysis
# Required Concept implementations
# ==========================================

# Unit I: Introduction to Python
# - Python basics: identifiers, keywords, variables, comments, I/O statement
# - Operators: arithmetic, relational, logical, assignment, membership
# - Conditional statements: if, else, elif
# - Iteration: for, while
# - String operations: indexing, slicing, concatenation
# - File handling: open, read, close

# Unit II: Python Data
# - List: Introduction, accessing, operations
# - Tuples: Introduction, accessing, operations
# - Dictionary: Introduction, operations, methods
# - Set: Creating, union, intersect, difference

# Unit III: Functions and Object-Oriented
# - Functions: definition, call, variable scope, types, arguments, lambda
# - Recursive function
# - OOP: Class, object, attributes, methods, constructor, encapsulation, inheritance, abstraction, polymorphism
# - Exception handling

# ----------------- FUNCTIONS -----------------
# Recursive function (Unit III) to calculate total words in all tweets
def count_words_recursive(tweet_list, index=0):
    if index >= len(tweet_list):
        return 0
    words = tweet_list[index].split()
    return len(words) + count_words_recursive(tweet_list, index + 1)

# Base class showcasing Abstraction and Methods
class OpinionAnalyzer:
    # Constructor and Attributes (Unit III)
    def __init__(self, filename):
        # Encapsulation (private attribute) -> starts with __
        self.__filename = filename 
        
        # Lists (Unit II)
        self.tweets = []
        
        # Sets (Unit II)
        self.positive_set = {"good", "great", "win", "support", "best", "awesome", "leader"}
        self.negative_set = {"bad", "terrible", "lose", "corrupt", "hate", "awful", "liar"}
        
        # Dictionary (Unit II)
        self.candidates = {"Candidate A": 0, "Candidate B": 0}
        
    def load_data(self):
        # File Handling and Exception Handling (Unit I, III)
        try:
            # open file (I/O)
            file = open(self.__filename, 'r')
            # Iteration: for loop
            for line in file:
                # String operations: basic processing
                clean_line = line.strip()
                if clean_line != "": # Conditional checking if not empty
                    self.tweets.append(clean_line) # List operation
            file.close() # Close file
            print("Data loaded successfully.")
        except FileNotFoundError:
            print("Error: The file was not found.")
            
    # Abstract method concept (Polymorphism placeholder)
    def analyze_tweet(self, tweet):
        pass

# Inheritance (Unit III)
class ElectionAnalysis(OpinionAnalyzer):
    def __init__(self, filename):
        # Call to parent constructor
        super().__init__(filename)
        self.total_processed = 0
        
    # Polymorphism: Method overriding
    def analyze_tweet(self, tweet):
        # String operations: indexing and slicing example (Unit I)
        if len(tweet) >= 5:
            first_letter = tweet[0]
            first_five = tweet[0:5]
        
        score = 0
        # String operations: split
        words = tweet.lower().split()
        
        # Iteration: while loop
        i = 0
        while i < len(words):
            word = words[i]
            # remove punctuation from word (basic string replacement)
            word = word.replace(".", "").replace("!", "").replace(",", "").replace("?", "")
            
            # Operators: membership (Unit I)
            if word in self.positive_set:
                score += 1 # Assignment operator
            # Conditional: elif (Unit I)
            elif word in self.negative_set:
                score -= 1
            i += 1
            
        return score

    def process_all(self):
        print("\n--- Processing Tweets ---")
        
        # Variable scope example: 'score_a' and 'score_b' are local variables
        score_a = 0
        score_b = 0
        
        for tweet in self.tweets:
            # Function call with argument
            current_score = self.analyze_tweet(tweet)
            self.total_processed += 1
            
            # String concatenation (Unit I)
            processed_msg = "Processed: " + tweet
            
            # Conditional statements (Unit I)
            if "Candidate A" in tweet:
                score_a += current_score # Operators: Arithmetic & Assignment
                self.candidates["Candidate A"] += 1 # Dictionary operation
            elif "Candidate B" in tweet:
                score_b += current_score
                self.candidates["Candidate B"] += 1
                
        # Tuples: returning multiple values (Unit II)
        return (score_a, score_b)

    def generate_report(self, scores_tuple):
        print("\n=== ELECTION OPINION REPORT ===")
        # Tuple accessing (Unit II)
        final_a = scores_tuple[0]
        final_b = scores_tuple[1]
        
        print("Candidate A total sentiment score:", final_a)
        print("Candidate B total sentiment score:", final_b)
        
        print("\nMention counts (Dictionary):", self.candidates)
        
        # Set operations: union, intersect, difference (Unit II)
        sample_set1 = {"Candidate A", "Candidate B", "Voters"}
        sample_set2 = {"Voters", "Elections"}
        print("\n--- Set Operations Demo ---")
        print("Union:", sample_set1.union(sample_set2))
        print("Intersection:", sample_set1.intersection(sample_set2))
        print("Difference:", sample_set1.difference(sample_set2))
        
        # Lambda function (Unit III)
        # Using lambda to get lengths of tweets
        get_length = lambda text: len(text)
        if len(self.tweets) > 0:
            print("\nLength of first tweet (using lambda):", get_length(self.tweets[0]))
            
        print("Total words in all tweets (using Recursion):", count_words_recursive(self.tweets))

# Main execution block
def main():
    # Object creation (Unit III)
    analyzer = ElectionAnalysis("tweets.txt")
    
    # Method vs Function:
    # 'analyzer.load_data()' is a method called on an object
    # 'count_words_recursive()' is a standalone function
    analyzer.load_data()
    
    # Check if loaded using logical operator
    if len(analyzer.tweets) > 0 and type(analyzer.tweets) == list:
        scores = analyzer.process_all()
        analyzer.generate_report(scores)
    else:
        print("No data to process.")

if __name__ == "__main__":
    main()
