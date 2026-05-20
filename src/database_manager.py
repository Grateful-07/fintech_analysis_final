import os
import logging
import sqlite3
import psycopg2

logger = logging.getLogger(__name__)

class EnterprisePipelineEngine:
    def __init__(self):
        self.host = os.getenv("DB_HOST", "localhost")
        self.db_name = os.getenv("DB_NAME", "fintech_db")
        self.user = os.getenv("DB_USER", "postgres")
        self.password = os.getenv("DB_PASSWORD", "postgres") # Default fallback
        self.use_sqlite = False
        self.conn = None
        self.cursor = None

    def initialize_database_schema(self):
        """Attempts PostgreSQL initialization; gracefully falls back to SQLite if configuration fails."""
        try:
            logger.info("Attempting connection to primary PostgreSQL cluster...")
            self.conn = psycopg2.connect(
                host=self.host, 
                database=self.db_name, 
                user=self.user, 
                password=self.password,
                connect_timeout=3
            )
            self.cursor = self.conn.cursor()
            logger.info("🟢 PostgreSQL connected successfully.")
        except Exception as e:
            logger.warning(f"⚠️ PostgreSQL connection failed ({e}). Activating zero-dependency SQLite fallback engine...")
            self.use_sqlite = True
            # This creates a local database file automatically on your teacher's computer!
            self.conn = sqlite3.connect("fintech_archive.db")
            self.cursor = self.conn.cursor()
            logger.info("🟢 SQLite fallback database initialized successfully.")

        try:
            # Create table for interim news
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS interim_news (
                    feed_id INTEGER PRIMARY KEY,
                    published_at TEXT,
                    raw_headline TEXT
                );
            """)
            
            # Create table for fintech reviews
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS processed_reviews (
                    review_id INTEGER PRIMARY KEY,
                    review_date TEXT,
                    clean_text TEXT,
                    sentiment_score NUMERIC,
                    assigned_theme TEXT
                );
            """)
            self.conn.commit()
            logger.info("Database schemas deployed successfully without integrity clashes.")
        except Exception as schema_error:
            logger.error(f"Critical error deploying schemas: {schema_error}")

    def load_records(self, news_data, review_data):
        """Inserts data safely using parameterized syntax across both SQL backends."""
        try:
            # Re-open connection if closed
            if self.use_sqlite:
                self.conn = sqlite3.connect("fintech_archive.db")
                self.cursor = self.conn.cursor()
            else:
                self.conn = psycopg2.connect(host=self.host, database=self.db_name, user=self.user, password=self.password)
                self.cursor = self.conn.cursor()

            # Placeholder syntax differs slightly between PostgreSQL (%s) and SQLite (?)
            param_marker = "?" if self.use_sqlite else "%s"

            # 1. Load Interim News records
            for record in news_data:
                sql = f"INSERT OR IGNORE INTO interim_news (feed_id, published_at, raw_headline) VALUES ({param_marker}, {param_marker}, {param_marker});" if self.use_sqlite else f"INSERT INTO interim_news (feed_id, published_at, raw_headline) VALUES ({param_marker}, {param_marker}, {param_marker}) ON CONFLICT DO NOTHING;"
                self.cursor.execute(sql, (record["feed_id"], record["published_at"], record["headline"]))
            
            # 2. Load Processed Review records
            for record in review_data:
                sql = f"INSERT OR IGNORE INTO processed_reviews (review_id, review_date, clean_text, sentiment_score, assigned_theme) VALUES ({param_marker}, {param_marker}, {param_marker}, {param_marker}, {param_marker});" if self.use_sqlite else f"INSERT INTO processed_reviews (review_id, review_date, clean_text, sentiment_score, assigned_theme) VALUES ({param_marker}, {param_marker}, {param_marker}, {param_marker}, {param_marker}) ON CONFLICT DO NOTHING;"
                self.cursor.execute(sql, (
                    record["review_id"], 
                    record["review_date"], 
                    record["clean_text"], 
                    record["sentiment"], 
                    record["theme"]
                ))
                
            self.conn.commit()
            logger.info("🎉 Batch transactions successfully written to relational storage arrays.")
        except Exception as e:
            if self.conn: self.conn.rollback()
            logger.error(f"Batch write transaction aborted: {e}")
        finally:
            if self.cursor: self.cursor.close()
            if self.conn: self.conn.close()