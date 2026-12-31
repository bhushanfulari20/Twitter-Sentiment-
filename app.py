from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

# Reuse our existing sentiment analysis and data-cleaning functions.
# Note: load_and_clean_data() already calls clean_text() from src/preprocessing.py.
from src.sentiment_analysis import (
    classify_sentiment,
    get_polarity,
    get_subjectivity,
    load_and_clean_data,
)

# Consistent colors for each sentiment across all charts
SENTIMENT_ORDER = ["Positive", "Neutral", "Negative"]
SENTIMENT_COLORS = {
    "Positive": "#2ecc71",
    "Neutral": "#95a5a6",
    "Negative": "#e74c3c",
}


def load_analyzed_data(file_path):
    """Load tweets dynamically and run the existing sentiment analysis pipeline."""
    # Step 1: Load CSV, remove missing/duplicate rows, and clean text
    df = load_and_clean_data(file_path)

    # Step 2: Calculate polarity, subjectivity, and sentiment label
    df["polarity"] = df["cleaned_text"].apply(get_polarity)
    df["subjectivity"] = df["cleaned_text"].apply(get_subjectivity)
    df["sentiment"] = df["polarity"].apply(classify_sentiment)

    return df


def main():
    # Configure the browser tab title and layout width
    st.set_page_config(
        page_title="Twitter Sentiment Analysis Dashboard",
        page_icon="📊",
        layout="wide",
    )

    # Main dashboard title and short description
    st.title("Twitter Sentiment Analysis Dashboard")
    st.write(
        "Interactive dashboard for exploring tweet sentiment using TextBlob, "
        "Streamlit, and Plotly."
    )

    # Build the path to data/tweets.csv relative to this file
    project_root = Path(__file__).resolve().parent
    data_path = project_root / "data" / "tweets.csv"

    # Make sure the dataset file exists before reading it
    if not data_path.exists():
        st.error(f"Dataset not found at: {data_path}")
        st.stop()

    # Load and analyze the latest version of data/tweets.csv
    df = load_analyzed_data(data_path)

    # Calculate overall totals, sentiment counts, and percentages
    total_tweets = len(df)
    sentiment_counts = (
        df["sentiment"]
        .value_counts()
        .reindex(SENTIMENT_ORDER, fill_value=0)
    )

    positive_count = int(sentiment_counts["Positive"])
    negative_count = int(sentiment_counts["Negative"])
    neutral_count = int(sentiment_counts["Neutral"])

    if total_tweets > 0:
        positive_pct = (positive_count / total_tweets) * 100
        negative_pct = (negative_count / total_tweets) * 100
        neutral_pct = (neutral_count / total_tweets) * 100
    else:
        positive_pct = 0.0
        negative_pct = 0.0
        neutral_pct = 0.0

    # --- KPI Metrics Section ---
    st.subheader("Overview")
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Tweets", total_tweets, "100.0% of dataset", delta_color="off", delta_arrow="off", border=True)
    col2.metric("Positive Tweets", positive_count, f"{positive_pct:.1f}% of total", delta_color="off", delta_arrow="off", border=True)
    col3.metric("Negative Tweets", negative_count, f"{negative_pct:.1f}% of total", delta_color="off", delta_arrow="off", border=True)
    col4.metric("Neutral Tweets", neutral_count, f"{neutral_pct:.1f}% of total", delta_color="off", delta_arrow="off", border=True)

    # Display percentages clearly in a compact summary table as well
    summary_df = pd.DataFrame(
        {
            "Sentiment": SENTIMENT_ORDER,
            "Count": [positive_count, neutral_count, negative_count],
            "Percentage (%)": [
                round(positive_pct, 1),
                round(neutral_pct, 1),
                round(negative_pct, 1),
            ],
        }
    )

    st.divider()

    # --- Interactive Plotly Visualizations ---
    st.subheader("Sentiment Visualizations")

    chart_col1, chart_col2 = st.columns(2)

    # 1. Bar chart: Sentiment counts
    with chart_col1:
        bar_fig = px.bar(
            summary_df,
            x="Sentiment",
            y="Count",
            color="Sentiment",
            color_discrete_map=SENTIMENT_COLORS,
            category_orders={"Sentiment": SENTIMENT_ORDER},
            text="Count",
            title="Sentiment Counts",
            hover_data={"Percentage (%)": ":.1f"},
        )
        bar_fig.update_traces(textposition="outside")
        bar_fig.update_layout(
            showlegend=False,
            xaxis_title="Sentiment",
            yaxis_title="Number of Tweets",
            yaxis=dict(dtick=1),
        )
        st.plotly_chart(bar_fig, width="stretch")

    # 2. Pie chart: Sentiment distribution
    with chart_col2:
        pie_fig = px.pie(
            summary_df,
            names="Sentiment",
            values="Count",
            color="Sentiment",
            color_discrete_map=SENTIMENT_COLORS,
            category_orders={"Sentiment": SENTIMENT_ORDER},
            title="Sentiment Distribution",
            hole=0.35,
        )
        pie_fig.update_traces(
            textposition="inside",
            textinfo="percent+label",
            hovertemplate="<b>%{label}</b><br>Tweets: %{value}<br>Share: %{percent}<extra></extra>",
        )
        st.plotly_chart(pie_fig, width="stretch")

    # 3. Histogram: Polarity scores
    hist_fig = px.histogram(
        df,
        x="polarity",
        color="sentiment",
        color_discrete_map=SENTIMENT_COLORS,
        category_orders={"sentiment": SENTIMENT_ORDER},
        nbins=15,
        range_x=[-1.05, 1.05],
        title="Distribution of Polarity Scores",
        labels={
            "polarity": "Polarity Score (-1.0 Negative to +1.0 Positive)",
            "count": "Number of Tweets",
            "sentiment": "Sentiment",
        },
        hover_data=["tweet_id"],
    )
    hist_fig.update_layout(
        xaxis_title="Polarity Score (-1.0 to +1.0)",
        yaxis_title="Number of Tweets",
        yaxis=dict(dtick=1),
        bargap=0.1,
    )
    st.plotly_chart(hist_fig, width="stretch")

    st.divider()

    # --- Sidebar Filters ---
    st.sidebar.header("Filter Tweets")
    selected_sentiment = st.sidebar.selectbox(
        "Select Sentiment",
        options=["All", "Positive", "Negative", "Neutral"],
        index=0,
    )
    search_query = st.sidebar.text_input(
        "Search Tweet Text",
        placeholder="e.g., Python, flight, workshop",
    )

    # Start with all analyzed tweets, then apply filter and search
    filtered_df = df.copy()

    if selected_sentiment != "All":
        filtered_df = filtered_df[filtered_df["sentiment"] == selected_sentiment]

    if search_query.strip():
        filtered_df = filtered_df[
            filtered_df["text"].str.contains(
                search_query.strip(),
                case=False,
                na=False,
                regex=False,
            )
        ]

    # --- Complete / Filtered Sentiment Analysis Table ---
    st.subheader("Sentiment Analysis Table")
    st.caption(f"Showing {len(filtered_df)} of {total_tweets} tweets")

    if filtered_df.empty:
        st.info("No tweets match your current filter and search query.")
    else:
        display_columns = [
            "tweet_id",
            "text",
            "cleaned_text",
            "polarity",
            "subjectivity",
            "sentiment",
        ]
        st.dataframe(
            filtered_df[display_columns],
            width="stretch",
            hide_index=True,
            column_config={
                "tweet_id": st.column_config.NumberColumn("Tweet ID", format="%d"),
                "text": st.column_config.TextColumn("Original Tweet", width="large"),
                "cleaned_text": st.column_config.TextColumn("Cleaned Tweet", width="large"),
                "polarity": st.column_config.NumberColumn("Polarity", format="%.4f"),
                "subjectivity": st.column_config.NumberColumn("Subjectivity", format="%.4f"),
                "sentiment": st.column_config.TextColumn("Sentiment"),
            },
        )


if __name__ == "__main__":
    main()
