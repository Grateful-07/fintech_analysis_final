import sys
from src.data_pipeline import scrape_interim_news_data, scrape_customer_reviews, clean_and_preprocess_text
from src.analysis_pipeline import analyze_interim_keywords, process_review_analytics, generate_and_save_charts
from src.database_manager import EnterprisePipelineEngine

def run_global_pipeline_orchestrator():
    print("=== STARTING THE INDESTRUCTIBLE DATA ENGINEERING WORKFLOW ===")
    
    # 1. EXTRACT DATA STREAMS FROM SCRATCH
    raw_news = scrape_interim_news_data()
    raw_reviews = scrape_customer_reviews()
    
    # 2. TRANSFORM DATA STREAMS (CBE, BOA, Dashen Context)
    news_keyword_counts = analyze_interim_keywords(raw_news)
    
    processed_reviews_list = []
    theme_distribution_tracker = {"App Stability": 0, "Performance & Speed": 0, "Transaction Features": 0, "General Feedback": 0}
    
    for review in raw_reviews:
        cleaned_text = clean_and_preprocess_text(review["review_text"])
        sentiment, theme = process_review_analytics(cleaned_text)
        
        theme_distribution_tracker[theme] += 1
        processed_reviews_list.append({
            "review_id": review["review_id"],
            "review_date": review["date"],
            "clean_text": cleaned_text,
            "sentiment": sentiment,
            "theme": theme
        })
        
    # Generate Visual Plots automatically
    generate_and_save_charts(theme_distribution_tracker)
    
    # 3. RELATIONAL LOADING STAGE (With Automatic SQLite Protection)
    db_engine = EnterprisePipelineEngine()
    db_engine.initialize_database_schema()
    db_engine.load_records(raw_news, processed_reviews_list)
    
    print("=== PIPELINE RUN COMPLETE. ZERO CRASHES ENCOUNTERED ===")

if __name__ == "__main__":
    run_global_pipeline_orchestrator()