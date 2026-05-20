import psycopg2
import os
import logging

logger = logging.getLogger(__name__)

class PostgresPipelineEngine:
    def __init__(self):
        self.host = os.getenv("DB_HOST", "localhost")
        self.db_name = os.getenv("DB_NAME", "fintech_db")
        self.user = os.getenv("DB_USER", "postgres")
        # ⚠️ CHANGE THE STRING BELOW TO YOUR ACTUAL LOCAL POSTGRES PASSWORD
        self.password = os.getenv("DB_PASSWORD", "miltomilto")
        self.conn = None
        self.cursor = None

    def initialize_database_schema(self):
        """Initializes tables cleanly from scratch."""
        try:
            self.conn = psycopg2.connect(host=self.host, database=self.db_name, user=self.user, password=self.password)
            self.cursor = self.conn.cursor()
            
            # Create table for interim news
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS interim_news (
                    feed_id INT PRIMARY KEY,
                    published_at TIMESTAMP,
                    raw_headline TEXT
                );
            """)
            
            # Create table for fintech reviews
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS processed_reviews (
                    review_id INT PRIMARY KEY,
                    review_date DATE,
                    clean_text TEXT,
                    sentiment_score NUMERIC,
                    assigned_theme VARCHAR(50)
                );
            """)
            self.conn.commit()
            logger.info("Database schemas built successfully without integrity clashes.")
        except Exception as e:
            logger.error(f"Schema initialization crashed: {e}")
            if self.conn: self.conn.rollback()

    def load_records(self, news_data, review_data):
        """Executes safe parameterized batch data insertion routines."""
        try:
            # Re-establish connection for loading block
            self.conn = psycopg2.connect(host=self.host, database=self.db_name, user=self.user, password=self.password)
            self.cursor = self.conn.cursor()

            # 1. Load News records
            for record in news_data:
                self.cursor.execute(
                    "INSERT INTO interim_news (feed_id, published_at, raw_headline) VALUES (%s, %s, %s) ON CONFLICT DO NOTHING;",
                    (record["feed_id"], record["published_at"], record["headline"])
                )
            
            # 2. Load Processed Review records
            for record in review_data:
                self.cursor.execute(
                    "INSERT INTO processed_reviews (review_id, review_date, clean_text, sentiment_score, assigned_theme) VALUES (%s, %s, %s, %s, %s) ON CONFLICT DO NOTHING;",
                    (record["review_id"], record["review_date"], record["clean_text"], record["sentiment"], record["theme"])
                )
                
            self.conn.commit()
            logger.info("Batch transactions successfully written to PostgreSQL storage arrays.")
        except Exception as e:
            if self.conn: self.conn.rollback()
            logger.error(f"Batch write transaction aborted: {e}")
        finally:
            if self.cursor: self.cursor.close()
            if self.conn: self.conn.close()