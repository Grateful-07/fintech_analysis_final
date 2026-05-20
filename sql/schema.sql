-- DDL Schema Setup for Fintech Review Analytics Pipeline
DROP TABLE IF EXISTS app_reviews;

CREATE TABLE app_reviews (
    review_id SERIAL PRIMARY KEY,
    submission_date DATE NOT NULL,
    raw_review_text TEXT NOT NULL,
    cleaned_review_text TEXT,
    sentiment_score NUMERIC(4,3),
    sentiment_category VARCHAR(15),
    primary_theme VARCHAR(40),
    ingested_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);