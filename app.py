import re
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(page_title="Public Sentiment Analysis", page_icon="💬", layout="wide")
st.title("💬 Public Sentiment Analysis")
st.caption("NLP sentiment, emotion and trend analysis")

POSITIVE = {
    "excellent": 3, "great": 2, "good": 2, "love": 3, "amazing": 3,
    "helpful": 2, "fast": 2, "easy": 2, "happy": 2, "satisfied": 2,
    "recommend": 2, "perfect": 3, "reliable": 2, "enjoy": 2, "best": 3,
}
NEGATIVE = {
    "bad": -2, "poor": -2, "hate": -3, "terrible": -3, "awful": -3,
    "slow": -2, "broken": -3, "disappointed": -2, "difficult": -2,
    "expensive": -2, "worst": -3, "problem": -2, "delay": -2, "refund": -2,
}
EMOTIONS = {
    "joy": {"love", "happy", "great", "excellent", "amazing", "enjoy"},
    "anger": {"hate", "angry", "awful", "terrible", "furious", "unacceptable"},
    "sadness": {"sad", "disappointed", "poor", "broken", "worst"},
    "trust": {"reliable", "recommend", "helpful", "trust", "easy"},
    "fear": {"worried", "scared", "delay", "risk", "problem"},
}


def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"http\S+|www\.\S+", " ", text)
    text = re.sub(r"[^a-z\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def analyze(text):
    words = clean_text(text).split()
    score = sum(POSITIVE.get(word, 0) + NEGATIVE.get(word, 0) for word in words)

    if score > 0:
        sentiment = "Positive"
    elif score < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    emotion_scores = {
        emotion: sum(word in lexicon for word in words)
        for emotion, lexicon in EMOTIONS.items()
    }
    emotion = max(emotion_scores, key=emotion_scores.get)
    if emotion_scores[emotion] == 0:
        emotion = "Neutral"
    return sentiment, emotion, score


@st.cache_data
def load_data():
    path = Path("data/reviews.csv")
    data = pd.read_csv(path, parse_dates=["Date"])
    data = data.dropna(subset=["Review"])
    return data


uploaded = st.sidebar.file_uploader("Upload CSV (Review, Date, Rating, Source)", type="csv")
if uploaded:
    df = pd.read_csv(uploaded)
else:
    df = load_data()

required = {"Review"}
missing = required - set(df.columns)
if missing:
    st.error(f"The dataset must contain a 'Review' column. Missing: {', '.join(sorted(missing))}")
    st.stop()

if "Date" in df.columns:
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
else:
    df["Date"] = pd.NaT

analyses = df["Review"].apply(analyze)
df["Cleaned_Review"] = df["Review"].apply(clean_text)
df["Sentiment"] = analyses.apply(lambda value: value[0])
df["Emotion"] = analyses.apply(lambda value: value[1])
df["Sentiment_Score"] = analyses.apply(lambda value: value[2])

sentiment_filter = st.sidebar.multiselect(
    "Sentiment", ["Positive", "Negative", "Neutral"],
    default=["Positive", "Negative", "Neutral"]
)
filtered = df[df["Sentiment"].isin(sentiment_filter)].copy()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Reviews", f"{len(filtered):,}")
c2.metric("Positive", f"{(filtered['Sentiment'] == 'Positive').sum():,}")
c3.metric("Negative", f"{(filtered['Sentiment'] == 'Negative').sum():,}")
c4.metric("Neutral", f"{(filtered['Sentiment'] == 'Neutral').sum():,}")

left, right = st.columns(2)
with left:
    counts = filtered["Sentiment"].value_counts().reset_index()
    counts.columns = ["Sentiment", "Count"]
    st.plotly_chart(
        px.pie(counts, names="Sentiment", values="Count", hole=.35, title="Sentiment Distribution"),
        use_container_width=True,
    )
with right:
    emotions = filtered["Emotion"].value_counts().reset_index()
    emotions.columns = ["Emotion", "Count"]
    st.plotly_chart(
        px.bar(emotions, x="Emotion", y="Count", color="Emotion", title="Dominant Emotion Distribution"),
        use_container_width=True,
    )

dated = filtered.dropna(subset=["Date"])
if not dated.empty:
    trend = dated.groupby([pd.Grouper(key="Date", freq="MS"), "Sentiment"]).size().reset_index(name="Count")
    st.plotly_chart(
        px.line(trend, x="Date", y="Count", color="Sentiment", markers=True, title="Monthly Sentiment Trend"),
        use_container_width=True,
    )

st.subheader("Top positive themes")
positive_words = " ".join(filtered.loc[filtered["Sentiment"] == "Positive", "Cleaned_Review"])
positive_counts = pd.Series(positive_words.split()).value_counts()
positive_counts = positive_counts.drop(labels=list(POSITIVE) + list(NEGATIVE), errors="ignore").head(10)
st.bar_chart(positive_counts)

st.subheader("Analyzed reviews")
st.dataframe(
    filtered[["Review", "Sentiment", "Sentiment_Score", "Emotion"]].sort_values(
        "Sentiment_Score", ascending=False
    ),
    use_container_width=True,
    hide_index=True,
)
st.download_button(
    "Download sentiment results",
    filtered.to_csv(index=False).encode("utf-8"),
    "sentiment_analysis_results.csv",
    "text/csv",
)
