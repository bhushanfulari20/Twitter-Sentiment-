from pathlib import Path
import pandas as pd
from textblob import TextBlob

# Import the existing text-cleaning function from preprocessing.py.
# The try/except lets this file work both when run directly
# (`python src/sentiment_analysis.py`) and when imported as a module.
try:
    from src.preprocessing import clean_text
except ImportError:
    from preprocessing import clean_text


def load_and_clean_data(file_path):
    """Load the tweet CSV file and apply the same cleaning steps as preprocessing.py."""
    df = pd.read_csv(file_path)

    # Remove rows with missing tweet text
    df = df.dropna(subset=["text"])

    # Remove duplicate tweets based on the original text
    df = df.drop_duplicates(subset=["text"]).copy()

    # Create the cleaned_text column using our existing cleaning function
    df["cleaned_text"] = df["text"].apply(clean_text)

    return df


def get_polarity(text):
    """Return sentiment polarity score from -1.0 (negative) to +1.0 (positive)."""
    blob = TextBlob(str(text))
    return blob.sentiment.polarity


def get_subjectivity(text):
    """Return sentiment subjectivity score from 0.0 (objective/fact) to 1.0 (subjective/opinion)."""
    blob = TextBlob(str(text))
    return blob.sentiment.subjectivity


def classify_sentiment(polarity):
    """Convert a numeric polarity score into a sentiment label."""
    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"


def main():
    # Build the path to data/tweets.csv relative to this file
    project_root = Path(__file__).resolve().parent.parent
    file_path = project_root / "data" / "tweets.csv"

    # Load and clean the tweet dataset
    df = load_and_clean_data(file_path)

    # Calculate polarity, subjectivity, and sentiment label in separate columns
    df["polarity"] = df["cleaned_text"].apply(get_polarity)
    df["subjectivity"] = df["cleaned_text"].apply(get_subjectivity)
    df["sentiment"] = df["polarity"].apply(classify_sentiment)

    # Display detailed results for every tweet
    print("=== Sentiment Analysis Results ===")
    for _, row in df.iterrows():
        print(f"Tweet {row['tweet_id']} [{row['sentiment']}]")
        print(f"  Original    : {row['text']}")
        print(f"  Cleaned     : {row['cleaned_text']}")
        print(f"  Polarity    : {row['polarity']:.4f}")
        print(f"  Subjectivity: {row['subjectivity']:.4f}")
        print()

    # Display a compact summary table
    print("=== Summary Table ===")
    print(df[["tweet_id", "polarity", "subjectivity", "sentiment"]].to_string(index=False))
    print()

    # Display total counts for each sentiment label
    print("=== Sentiment Counts ===")
    print(df["sentiment"].value_counts().to_string())


if __name__ == "__main__":
    main()
