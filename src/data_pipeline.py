import re
import pandas as pd
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# Quietly fetch all necessary natural language processing assets
nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)  # <-- Added this line to fix your error!
nltk.download('stopwords', quiet=True)

class FintechReviewProcessor:
# ... the rest of your file stays exactly the same ...
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
        # Add industry-specific words that don't help sentiment
        self.stop_words.update(['app', 'bank', 'fintech'])

    def fetch_scraped_data(self):
        """
        Simulates the raw scraped reviews pipeline data.
        """
        raw_reviews = [
            {"review_id": 1, "date": "2026-05-18", "review_text": "The login process is incredibly slow! It takes forever. Fix this."},
            {"review_id": 2, "date": "2026-05-19", "review_text": "I love the new transfer feature, it is so fast and clean."},
            {"review_id": 3, "date": "2026-05-20", "review_text": "Worst update ever. Keeps crashing when I try to view my statement."},
            {"review_id": 4, "date": "2026-05-20", "review_text": "Decent app but customer service response time is quite delayed."}
        ]
        return pd.DataFrame(raw_reviews)

    def clean_text(self, text):
        """
        Removes HTML tags, punctuation, normalizes case, and drops stopwords.
        """
        if not isinstance(text, str):
            return ""
        
        # Lowercase normalization
        text = text.lower()
        
        # Remove special characters and punctuation
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        
        # Tokenization
        tokens = word_tokenize(text)
        
        # Filter out stopwords
        filtered_tokens = [word for word in tokens if word not in self.stop_words]
        
        return " ".join(filtered_tokens)

    def run_pipeline(self):
        print("[!] Extracting raw reviews...")
        df = self.fetch_scraped_data()
        
        print("[!] Running preprocessing (tokenization & normalization)...")
        df['cleaned_text'] = df['review_text'].apply(self.clean_text)
        return df

if __name__ == "__main__":
    processor = FintechReviewProcessor()
    data = processor.run_pipeline()
    print("\n--- Preview of Preprocessed Data ---")
    print(data[['review_id', 'cleaned_text']])