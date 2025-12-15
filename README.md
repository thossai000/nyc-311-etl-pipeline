# NYC 311 ETL Pipeline

An end-to-end data engineering project demonstrating ETL best practices with Python, PostgreSQL, and FastAPI.

## Why I Built This

This project showcases practical data engineering skills relevant to enterprise supply chain analytics:

- **Extract**: Pull real-time data from NYC Open Data API (mirrors procurement/work order feeds)
- **Load**: Bulk insert using PostgreSQL COPY command (handles high-volume data efficiently)
- **Transform**: Process and aggregate using pandas with memory-efficient join patterns
- **Serve**: Expose analytics via RESTful API endpoints

The NYC 311 dataset mirrors supply chain data patterns—service requests function like work orders with status tracking, timestamps, categories, and response time metrics.

## Architecture

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│   NYC 311 API   │────▶│  Raw JSON Files │────▶│ Staging Tables  │
│  (Data Source)  │     │  (data/raw/)    │     │   (staging.*)   │
└─────────────────┘     └─────────────────┘     └────────┬────────┘
                                                         │
                                                         ▼
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│   FastAPI       │◀────│ Analytics Views │◀────│ Analytics Tables│
│  (Port 8000)    │     │   (Aggregated)  │     │  (analytics.*)  │
└─────────────────┘     └─────────────────┘     └─────────────────┘
```

**Data Flow:**
1. Extract from API → Save raw JSON (preserves source data)
2. Bulk load to staging → Uses COPY for performance (~100k rows/sec)
3. Transform to analytics → Pandas processing with bucket joins
4. Serve via API → Query aggregated metrics without touching raw data

## Quick Start

```bash
# Clone and setup
git clone <repo-url>
cd ETLdemo

# Create virtual environment
python -m venv ETL_Demo/venv
.\ETL_Demo\venv\Scripts\Activate.ps1  # Windows
source ETL_Demo/venv/bin/activate      # Linux/Mac

# Install dependencies
python -m pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your PostgreSQL credentials

# Setup database
psql -U postgres -c "CREATE DATABASE etl_demo;"
psql -U postgres -d etl_demo -f ETL_Demo/sql/01_create_schemas.sql
psql -U postgres -d etl_demo -f ETL_Demo/sql/02_staging_tables.sql
psql -U postgres -d etl_demo -f ETL_Demo/sql/03_analytics_tables.sql
psql -U postgres -d etl_demo -f ETL_Demo/sql/04_views.sql

# Run pipeline
python project_files/run_pipeline.py

# Start API
uvicorn ETL_Demo.src.api.main:app --port 8000
```

## Project Structure

```
ETLdemo/
├── ETL_Demo/
│   ├── src/
│   │   ├── config.py           # Environment-based configuration
│   │   ├── extract/
│   │   │   └── fetch_311.py    # API extraction with retry logic
│   │   ├── load/
│   │   │   └── bulk_load.py    # PostgreSQL COPY operations
│   │   ├── transform/
│   │   │   └── process.py      # Pandas transformations
│   │   └── api/
│   │       └── main.py         # FastAPI endpoints
│   ├── sql/                    # Database schema scripts
│   ├── data/raw/               # Extracted JSON files
│   └── tests/                  # Unit tests
├── .env.example                # Environment template
├── requirements.txt
└── README.md
```

## Key Technical Decisions

| Decision | Rationale |
|----------|-----------|
| **Staging + Analytics schemas** | Preserves raw data for audit trails; analytics tables are optimized for queries |
| **COPY vs INSERT** | COPY achieves ~100k rows/sec vs ~500 rows/sec for individual inserts |
| **Sort-merge-bucket join** | Memory-efficient for large datasets; partitions data to reduce peak memory |
| **Connection pooling** | Reuses connections (min=2, max=10) to reduce overhead under load |
| **Environment variables** | Credentials never hardcoded; follows 12-factor app principles |

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/health` | GET | Health check with database connectivity |
| `/stats/summary` | GET | Aggregate statistics by complaint type |
| `/stats/borough/{name}` | GET | Borough-specific metrics |
| `/stats/response-times` | GET | Average response time analysis |
| `/docs` | GET | Interactive Swagger documentation |

## What I Learned

Building this project reinforced several concepts:

1. **Bulk loading matters**: Moving from row-by-row inserts to COPY improved load times by 200x
2. **Schema separation pays off**: Keeping staging and analytics separate made debugging much easier
3. **Error handling is essential**: APIs fail; retry logic with exponential backoff prevents cascading failures
4. **Configuration management**: Environment variables are non-negotiable for any code that might be shared

## Limitations & Future Improvements

**Current Limitations:**
- Single-node deployment (no distributed processing)
- No incremental loading (full refresh only)
- Basic error recovery (no dead-letter queue)
- In-memory transforms (limited by available RAM)

**Potential Enhancements:**
- Add Apache Airflow for orchestration
- Implement CDC (Change Data Capture) for incremental loads
- Add data quality checks with Great Expectations
- Deploy to cloud with Terraform

## Running Tests

```bash
pytest ETL_Demo/tests/ -v
pytest ETL_Demo/tests/ --cov=ETL_Demo/src --cov-report=html
```

## Requirements

- Python 3.9+
- PostgreSQL 14+
- ~500MB disk space for sample data

## License

MIT

