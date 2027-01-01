# Twitter Sentiment Dashboard

An interactive Python web dashboard that cleans tweet text, analyzes sentiment using **TextBlob**, and visualizes the results with **Streamlit** and **Plotly**. Built as part of a Python Developer Internship project using a local sample dataset (no live Twitter/X API required).

## Features

- **Text Preprocessing (`src/preprocessing.py`):** Converts text to lowercase, removes URLs, strips `@` and `#` symbols while keeping the words, removes punctuation, and cleans extra whitespace.
- **Sentiment Analysis (`src/sentiment_analysis.py`):** Removes missing/duplicate rows, calculates TextBlob **polarity** (`-1.0` negative to `+1.0` positive) and **subjectivity** (`0.0` factual to `1.0` opinionated), and classifies each tweet as **Positive**, **Negative**, or **Neutral**.
- **KPI Overview Cards:** Displays total tweet count alongside Positive, Negative, and Neutral counts and percentages.
- **Interactive Plotly Charts:**
  - **Bar chart:** Sentiment counts across all three categories with hover percentages.
  - **Pie (donut) chart:** Sentiment distribution percentages.
  - **Histogram:** Polarity score distribution colored by sentiment.
- **Sidebar Filtering & Search:** Filter tweets by sentiment (`All`, `Positive`, `Negative`, `Neutral`) and search tweet text (case-insensitive plain-text matching).
- **Interactive Data Table:** Displays Tweet ID, original tweet, cleaned tweet, polarity, subjectivity, and sentiment label, with live row counts and a helpful message when no rows match.
- **Dynamic Data Loading:** Reads `data/tweets.csv` dynamically using your existing preprocessing and sentiment modules without duplicating logic.

## Technologies Used

- **Python** (3.13+)
- **Pandas** (`3.1.2`) — loading, cleaning, and filtering tabular data
- **TextBlob** (`0.20.1`) — polarity and subjectivity sentiment scoring
- **Streamlit** (`1.69.0`) — interactive web dashboard UI
- **Plotly** (`7.3.0`) — interactive bar, pie, and histogram charts

## Installation Instructions

1. **Open a terminal in the project folder:**
   ```powershell
   cd Twitter-Sentiment-Dashboard
   ```

2. **Create a virtual environment (if `.venv` does not already exist):**
   ```powershell
   python -m venv .venv
   ```

3. **Activate the virtual environment:**
   - **Windows (PowerShell):**
     ```powershell
     .\.venv\Scripts\Activate.ps1
     ```
   - **macOS / Linux:**
     ```bash
     source .venv/bin/activate
     ```

4. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

## How to Run the Application

With the virtual environment activated, run:

```powershell
streamlit run app.py
```

Or run directly on Windows PowerShell without activating `.venv` first:

```powershell
.\.venv\Scripts\streamlit.exe run app.py
```

Then open your browser to:

```text
http://localhost:8501
```

### Optional: Run Standalone Python Modules

You can also run the data-cleaning and sentiment analysis scripts directly in the terminal:

```powershell
python src/preprocessing.py
python src/sentiment_analysis.py
```

## Project Folder Structure

```text
Twitter-Sentiment-Dashboard/
├── data/
│   └── tweets.csv              # Sample dataset of 15 tweets
├── src/
│   ├── preprocessing.py        # Text cleaning functions
│   └── sentiment_analysis.py   # Data loading and TextBlob sentiment logic
├── app.py                      # Interactive Streamlit dashboard
├── requirements.txt            # Python package dependencies
├── .gitignore                  # Files and folders excluded from Git
└── README.md                   # Project documentation
```

## Sample Dataset Results

With the included `data/tweets.csv` (15 tweets), TextBlob produces:

| Sentiment | Count | Percentage |
|-----------|-------|------------|
| Positive  | 6     | 40.0%      |
| Negative  | 5     | 33.3%      |
| Neutral   | 4     | 26.7%      |
| **Total** | **15** | **100.0%** |

> **Note:** Tweet #14 (*"Downloaded the latest dataset version from the repository for review. #Data"*) is scored as **Positive** (`0.5000`) because TextBlob treats the word `"latest"` as positive.
