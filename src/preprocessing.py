import re
import pandas as pd


def clean_text(text):
    """Clean a single tweet while preserving mention and hashtag words."""
    # Make sure the input is a string
    text = str(text)

    # 1. Convert text to lowercase
    text = text.lower()

    # 2. Remove URLs (http, https, or www links)
    text = re.sub(r"http\S+|www\S+", "", text)

    # 3. Remove @ and # symbols, keeping the words after them
    text = re.sub(r"[@#]", "", text)

    # 4. Remove punctuation (keep only letters, numbers, and spaces)
    text = re.sub(r"[^a-z0-9\s]", "", text)

    # 5. Remove extra spaces and trim leading/trailing spaces
    text = re.sub(r"\s+", " ", text).strip()

    return text


def main():
    # Load the CSV dataset into a Pandas DataFrame
    file_path = "data/tweets.csv"
    df = pd.read_csv(file_path)

    # Display the first five records
    print("=== First 5 Tweets ===")
    print(df.head())
    print()

    # Display dataset information and total tweet count
    print("=== Dataset Information ===")
    df.info()
    print(f"\nTotal tweet count: {len(df)}")
    print()

    # Handle missing values in the 'text' column
    missing_before = df["text"].isna().sum()
    df = df.dropna(subset=["text"])
    print(f"Missing tweet rows removed: {missing_before}")

    # Handle duplicate tweets based on the 'text' column
    duplicates_before = df.duplicated(subset=["text"]).sum()
    df = df.drop_duplicates(subset=["text"])
    print(f"Duplicate tweets removed: {duplicates_before}")
    print(f"Total tweet count after cleaning rows: {len(df)}")
    print()

    # Apply the text-cleaning function to every tweet
    df["cleaned_text"] = df["text"].apply(clean_text)

    # Display original vs cleaned text for verification
    print("=== Cleaned Tweets ===")
    for _, row in df.iterrows():
        print(f"Tweet {row['tweet_id']}:")
        print(f"  Original: {row['text']}")
        print(f"  Cleaned : {row['cleaned_text']}")


if __name__ == "__main__":
    main()
