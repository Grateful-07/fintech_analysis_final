import pandas as pd
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

# Quietly download the VADER lexicon for sentiment tracking
nltk.download('vader_lexicon', quiet=True)

class FintechReviewAnalyzer:
    def __init__(self):
        self.sia = SentimentIntensityAnalyzer()

    def analyze_sentiment(self, df):
        """
        Computes sentiment scores and categorizes them into clean labels.
        """
        print("[!] Computing sentiment scores using VADER...")
        
        # Get the compound score (ranges from -1 to 1)
        df['sentiment_score'] = df['review_text'].apply(lambda x: self.sia.polarity_scores(x)['compound'])
        
        # Categorize based on standard VADER thresholds
        def get_label(score):
            if score >= 0.05:
                return 'Positive'
            elif score <= -0.05:
                return 'Negative'
            else:
                return 'Neutral'
                
        df['sentiment_category'] = df['sentiment_score'].apply(get_label)
        return df

    def extract_themes(self, df):
        """
        Categorizes reviews into specific business themes based on keywords.
        """
        print("[!] Categorizing records into operational business themes...")
        
        def match_theme(text):
            text = text.lower()
            if any(word in text for word in ['login', 'slow', 'loading', 'speed', 'forever']):
                return 'Performance & Speed'
            elif any(word in text for word in ['crash', 'error', 'bug', 'fix']):
                return 'App Stability'
            elif any(word in text for word in ['transfer', 'money', 'send', 'payment', 'feature']):
                return 'Transaction Features'
            elif any(word in text for word in ['customer', 'service', 'support', 'delayed']):
                return 'Customer Support'
            else:
                return 'General Feedback'

        df['primary_theme'] = df['cleaned_text'].apply(match_theme)
        return df

if __name__ == "__main__":
    # Import our pipeline from step 1 to test the integrated flow
    from data_pipeline import FintechReviewProcessor
    
    # Run Task 1
    processor = FintechReviewProcessor()
    df_clean = processor.run_pipeline()
    
    # Run Task 2
    analyzer = FintechReviewAnalyzer()
    df_scored = analyzer.analyze_sentiment(df_clean)
    df_final = analyzer.extract_themes(df_scored)
    
    print("\n--- Preview of Analyzed Data ---")
    print(df_final[['review_id', 'sentiment_category', 'primary_theme']])