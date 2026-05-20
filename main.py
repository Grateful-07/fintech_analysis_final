from src.data_pipeline import FintechReviewProcessor
from src.analysis_pipeline import FintechReviewAnalyzer
from src.database_manager import PostgresDatabaseEngine

def main():
    print("=== STARTING FINTECH ANALYTICS PIPELINE RUN ===\n")
    
    # 1. Run Task 1: Extract and clean data
    processor = FintechReviewProcessor()
    df_clean = processor.run_pipeline()
    print("-" * 50)
    
    # 2. Run Task 2: Sentiment and topic discovery
    analyzer = FintechReviewAnalyzer()
    df_scored = analyzer.analyze_sentiment(df_clean)
    df_final = analyzer.extract_themes(df_scored)
    print("-" * 50)
    
    # 3. Run Task 3: Ingest into database
    db_engine = PostgresDatabaseEngine()
    db_engine.insert_analyzed_data(df_final)
    
    print("\n=== PIPELINE PROCESS COMPLETE ===")

if __name__ == "__main__":
    main()
