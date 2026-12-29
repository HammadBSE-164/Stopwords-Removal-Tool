# Stopword Removal Tool (NLP Project)
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.tokenize import RegexpTokenizer

# Download the required NLTK data (only needed the first time)
nltk.download("stopwords", quiet=True)
nltk.download("wordnet", quiet=True)

STOP_WORDS = set(stopwords.words("english"))
# A token is a word or number; apostrophes and hyphens inside it are kept
tokenizer = RegexpTokenizer(r"[a-z0-9]+(?:['-][a-z0-9]+)*")
stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()


def remove_stopwords(text):
    """Return all tokens of the text and the tokens left after removing stopwords."""
    # Preprocessing: lowercase and use one kind of apostrophe
    text = text.lower().replace("\u2019", "'")
    tokens = tokenizer.tokenize(text)
    filtered = [word for word in tokens if word not in STOP_WORDS]
    return tokens, filtered


def show_results(text):
    """Print the result of each processing step."""
    tokens, filtered = remove_stopwords(text)
    removed = [word for word in tokens if word in STOP_WORDS]

    print("\nTokens           :", tokens)
    print("Removed stopwords:", removed)
    print("Clean text       :", " ".join(filtered))
    print("Stemmed          :", [stemmer.stem(word) for word in filtered])
    print("Lemmatized       :", [lemmatizer.lemmatize(word) for word in filtered])
    print(f"Word count       : {len(tokens)} before, {len(filtered)} after\n")


def main():
    print("=== Stopword Removal Tool ===")
    while True:
        text = input("Enter English text (or type 'exit' to quit): ").strip()
        if text.lower() == "exit":
            print("Goodbye!")
            break
        if not text:
            print("Please enter some text.")
            continue
        show_results(text)


if __name__ == "__main__":
    main()
