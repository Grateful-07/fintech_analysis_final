# End-to-End Fintech Review Analytics Pipeline

An end-to-end data engineering and text analytics pipeline that extracts unstructured fintech customer application reviews, performs natural language processing (NLP) sentiment scoring and thematic categorization, and orchestrates robust bulk data ingestion into a relational PostgreSQL database.

## Project Structure

* **src/**: Contains core application execution modules (`data_pipeline.py`, `analysis_pipeline.py`, `database_manager.py`).
* **sql/**: Production database structure initialization scripts (`schema.sql`).
* **docs/**: High-level strategic analytics and system engineering evaluations (`insights_report.md`).
* **main.py**: Central automation pipeline execution orchestrator.

## Technical Setup & Installation

### 1. Install Dependencies
```bash
pip install -r requirements.txt

- `docs/`: High-level strategic analytics and system engineering evaluations.
  - `insights_report.md`: Deep-dive data & business metrics report.
  - `code_documentation.md`: Detailed function-by-function technical walkthrough.

  ## Development Best Practices Enforced

### 1. Git & Version Control Workflow
* **Conventional Commits:** All code modifications must follow structured semantic commit prefixes (`feat:`, `fix:`, `docs:`, `refactor:`).
* **Branch Isolation:** Development must occur on isolated feature branches (e.g., `feat/analytics-indexing`) and integrated into `main` via reviewed Pull Requests.
* **Secret Management:** Strict reliance on `.gitignore` policies to ensure local database configurations, passwords, and cache paths never leak to remote trees.

### 2. Python Code Quality Architecture
* **PEP 8 Compliance:** Enforces clean, standardized naming architectures (`Snake_Case` for processing functions, `PascalCase` for database engines).
* **Strong Type Hinting:** All system module methods must utilize explicit parameter and return typing (e.g., `def calculate_sentiment(text: str) -> float`) to ensure runtime stability.
* **Fail-Safe Persistence:** Database interaction loops must utilize transaction wrappers (`try/except/finally`) with automatic state rollbacks (`connection.rollback()`) to protect relational database integrity from execution anomalies.