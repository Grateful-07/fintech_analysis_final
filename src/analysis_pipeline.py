import os
import matplotlib.pyplot as plt
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import nltk

# Ensure the required lexicon is silently downloaded locally
try:
    nltk.data.find('sentiment/vader_lexicon.zip')
except LookupError:
    nltk.download('vader_lexicon', quiet=True)

sia = SentimentIntensityAnalyzer()

def analyze_interim_keywords(news_records: list) -> dict:
    """Calculates frequency distributions from the interim news data headlines."""
    word_counts = {}
    for record in news_records:
        cleaned = record["headline"].lower().split()
        for word in cleaned:
            if len(word) > 4: # Isolate descriptive keywords
                word_counts[word] = word_counts.get(word, 0) + 1
    return word_counts

def process_review_analytics(review_text: str) -> tuple:
    """Calculates exact VADER sentiment scores and assigns a deterministic business theme."""
    # Compute Sentiment
    scores = sia.polarity_scores(review_text)
    compound_score = scores["compound"]
    
    # Thematic Keyword Routing Matrix
    text_lower = review_text.lower()
    if any(kw in text_lower for kw in ["crash", "bug", "freeze", "error", "close"]):
        theme = "App Stability"
    elif any(kw in text_lower for kw in ["slow", "lag", "wait", "loading", "timeout"]):
        theme = "Performance & Speed"
    elif any(kw in text_lower for kw in ["transfer", "wallet", "money", "send", "balance"]):
        theme = "Transaction Features"
    else:
        theme = "General Feedback"
        
    return compound_score, theme

def generate_and_save_charts(theme_metrics: dict, output_path: str = "docs/assets/trend_chart.png") -> None:
    """Generates the required automated pipeline visualizations."""
    dir_name = os.path.dirname(output_path)
    if not os.path.exists(dir_name):
        os.makedirs(dir_name)
        
    categories = list(theme_metrics.keys())
    counts = list(theme_metrics.values())
    
    plt.figure(figsize=(8, 4))
    plt.bar(categories, counts, color=['#ef4444', '#f59e0b', '#10b981', '#6b7280'], edgecolor='black')
    plt.title("Automated Operational Risk Mapping", fontsize=12, fontweight='bold')
    plt.xlabel("Product Domain Subsystem")
    plt.ylabel("Flagged Issue Counts")
    plt.grid(axis='y', linestyle='--', alpha=0.5)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close()
    print(f"[SUCCESS] Pipeline visualization compiled and written to: {output_path}")