import os
import psycopg2
from psycopg2.extras import execute_values

class PostgresDatabaseEngine:
    def __init__(self):
        # Grabs configurations from your system environment with safe fallbacks
        self.host = os.getenv("DB_HOST", "localhost")
        self.dbname = os.getenv("DB_NAME", "fintech_db")
        self.user = os.getenv("DB_USER", "postgres")
        self.password = os.getenv("DB_PASSWORD", "miltomilto") 

    def get_connection(self):
        return psycopg2.connect(
            host=self.host,
            database=self.dbname,
            user=self.user,
            password=self.password
        )

    def insert_analyzed_data(self, dataframe):
        """
        Performs optimized bulk insertion of our data pipeline results into PostgreSQL.
        """
        print(f"[!] Target Database Engine Connecting to host: {self.host}...")
        
        # Structure the dataframe columns exactly how our SQL schema expects them
        records = list(dataframe[[
            'date', 'review_text', 'cleaned_text', 
            'sentiment_score', 'sentiment_category', 'primary_theme'
        ]].itertuples(index=False, name=None))

        query = """
            INSERT INTO app_reviews (
                submission_date, raw_review_text, cleaned_review_text, 
                sentiment_score, sentiment_category, primary_theme
            ) VALUES %s;
        """

        conn = None
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            print(f"[!] Executing batch transaction wrapper for {len(records)} records...")
            execute_values(cursor, query, records)
            
            conn.commit()
            print("[+] Ingestion transactional save completed successfully without conflicts!")
            cursor.close()
        except Exception as e:
            if conn:
                conn.rollback()
            print(f"[-] Database Error Encountered: {e}")
        finally:
            if conn:
                conn.close()