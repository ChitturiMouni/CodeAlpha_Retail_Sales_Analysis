import re
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "reviews.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

POSITIVE = {"excellent", "great", "good", "love", "amazing", "helpful", "fast", "easy", "happy", "satisfied", "recommend", "perfect", "reliable", "enjoy", "best"}
NEGATIVE = {"bad", "poor", "hate", "terrible", "awful", "slow", "broken", "disappointed", "difficult", "expensive", "worst", "problem", "delay", "refund"}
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
    score = sum(1 for word in words if word in POSITIVE) - sum(1 for word in words if word in NEGATIVE)
    sentiment = "Positive" if score > 0 else "Negative" if score < 0 else "Neutral"
    emotion_scores = {emotion: sum(word in lexicon for word in words) for emotion, lexicon in EMOTIONS.items()}
    emotion = max(emotion_scores, key=emotion_scores.get)
    if emotion_scores[emotion] == 0:
        emotion = "Neutral"
    return sentiment, emotion, score


df = pd.read_csv(DATA)
df = df.dropna(subset=["Review"])
df["Cleaned_Review"] = df["Review"].apply(clean_text)
results = df["Review"].apply(analyze)
df["Sentiment"] = results.apply(lambda value: value[0])
df["Emotion"] = results.apply(lambda value: value[1])
df["Sentiment_Score"] = results.apply(lambda value: value[2])

print("\n--- TEXT DATA OVERVIEW ---")
print("Shape:", df.shape)
print("Missing reviews:", df["Review"].isna().sum())
print("Duplicate reviews:", df["Review"].duplicated().sum())

print("\n--- SENTIMENT DISTRIBUTION ---")
print(df["Sentiment"].value_counts())
print("\n--- EMOTION DISTRIBUTION ---")
print(df["Emotion"].value_counts())
print("\n--- SOURCE DISTRIBUTION ---")
if "Source" in df.columns:
    print(df["Source"].value_counts())

df.to_csv(OUT / "sentiment_analysis_results.csv", index=False)
print(f"\nResults saved in: {OUT / 'sentiment_analysis_results.csv'}")
