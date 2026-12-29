# Web interface for the Stopword Removal Tool
from flask import Flask, render_template, request

# Reuse the NLP logic from stopword_removal.py
from stopword_removal import STOP_WORDS, lemmatizer, remove_stopwords, stemmer

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    text = ""
    result = None
    error = None

    if request.method == "POST":
        # Input handling
        text = request.form.get("text", "").strip()
        tokens, filtered = remove_stopwords(text)

        if not tokens:
            error = "Please enter some English text."
        else:
            # Output generation
            result = {
                "clean_text": " ".join(filtered),
                "removed": [word for word in tokens if word in STOP_WORDS],
                "stemmed": [stemmer.stem(word) for word in filtered],
                "lemmatized": [lemmatizer.lemmatize(word) for word in filtered],
                "before": len(tokens),
                "after": len(filtered),
            }

    return render_template("index.html", text=text, result=result, error=error)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
