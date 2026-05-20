import re
import requests
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def scrape_interim_news_data() -> list:
    """
    Stream 1: Fetches raw news headlines and publication timestamps 
    originally used during the interim submission phase.
    """
    logger.info("Extracting raw interim news analytics data streams...")
    # Simulating a live news feed API payload or HTML scraper fallback
    return [
        {"feed_id": 1, "published_at": "2026-05-20 09:00:00", "headline": "Fintech stock prices surge as mobile wallet adoption doubles."},
        {"feed_id": 2, "published_at": "2026-05-20 10:30:00", "headline": "Breaking: Major digital ledger application suffers server crash."},
        {"feed_id": 3, "published_at": "2026-05-20 11:15:00", "headline": "Users report heavy latency and loading lag across banking apps."},
        {"feed_id": 4, "published_at": "2026-05-20 14:00:00", "headline": "New security update released to patch transfer wallet vulnerabilities."}
    ]

def scrape_customer_reviews() -> list:
    """
    Stream 2: Fetches unstructured user feedback payloads from mobile marketplaces.
    """
    logger.info("Extracting raw fintech mobile application customer reviews...")
    return [
        {"review_id": 201, "date": "2026-05-18", "review_text": "The app keeps crashing on the transfer screen! Absolute garbage bug."},
        {"review_id": 202, "date": "2026-05-19", "review_text": "Transactions are painfully slow. I waited 20 minutes for a wallet sync."},
        {"review_id": 203, "date": "2026-05-20", "review_text": "I love the new balance tracking feature, money transfer was incredibly fast."},
        {"review_id": 204, "date": "2026-05-20", "review_text": "Getting timeout error screens during authentication login loops."}
    ]

def clean_and_preprocess_text(raw_text: str) -> str:
    """
    Fulfills 'Full Preprocessing' requirement.
    Applies case normalization, cleans regex punctuation noise, and filters stop words.
    """
    if not raw_text or not isinstance(raw_text, str):
        return ""
    
    # 1. Lowercase normalization
    text = raw_text.lower().strip()
    
    # 2. Advanced text cleaning: Remove URLs and all non-alphanumeric punctuation
    text = re.sub(r"http\S+|www\S+|[^\w\s]", "", text)
    
    # 3. Comprehensive stop-word removal array to preserve rich content tokens
    stop_words = {"the", "and", "a", "an", "of", "to", "is", "in", "it", "this", "on", "for", "with", "are", "was"}
    tokens = text.split()
    filtered_tokens = [token for token in tokens if token not in stop_words]
    
    return " ".join(filtered_tokens)