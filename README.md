# CodeAlpha Project: Sentiment Analysis

This project analyzes text reviews and classifies them as positive, negative or neutral. It also identifies a dominant emotion and visualizes sentiment patterns over time.

## Features
- Text cleaning and lexicon-based NLP analysis
- Positive, negative and neutral sentiment classification
- Emotion detection for joy, anger, sadness, trust and fear
- Interactive Streamlit dashboard
- CSV upload support
- Monthly sentiment trends and downloadable results

## Dataset
The bundled `data/reviews.csv` file contains generated demonstration reviews and is not real Amazon, social-media or news data. It is suitable for demonstrating the workflow. Replace it or upload a CSV containing at least a `Review` column. Optional columns are `Date`, `Rating` and `Source`.

## Setup
```bash
pip install -r requirements.txt
```

## Run the analysis
```bash
python eda_analysis.py
```

## Run the dashboard
```bash
streamlit run app.py
```

## Interpretation
The bundled lexicon is a simple demonstration classifier. It may misclassify sarcasm, slang or domain-specific language. For a production system, evaluate a larger labeled dataset and consider VADER or a supervised NLP model.
