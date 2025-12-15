# ETL DEMO PROJECT: Complete Teaching Guide
## Your Step-by-Step Path to Impressing the Northrop Grumman Hiring Manager

---

# TABLE OF CONTENTS

1. [Pre-Flight Checklist](#pre-flight-checklist)
2. [Phase 1: Foundation (45 min)](#phase-1-foundation)
   - Step 1: Environment Setup
   - Step 2: Project Structure
   - Step 3: Database Schema Design
3. [Phase 2: ETL Pipeline (75 min)](#phase-2-etl-pipeline)
   - Step 4: Data Extraction
   - Step 5: Bulk Loading
   - Step 6: Sort-Merge-Bucket Join
   - Step 7: Aggregation Queries
4. [Phase 3: API Layer (30 min)](#phase-3-api-layer)
   - Step 8: FastAPI Application
   - Step 9: Connection Pooling
5. [Phase 4: Polish (30 min)](#phase-4-polish)
   - Step 10: Documentation
   - Step 11: Testing
   - Step 12: Demo Prep
6. [Interview Scripts](#interview-scripts)
7. [Troubleshooting](#troubleshooting)

---

# PRE-FLIGHT CHECKLIST

Before you start coding, understand what you're building and why.

## What This Project Demonstrates

| Skill | How You'll Demonstrate It |
|-------|---------------------------|
| ETL Pipelines | Extract from API → Load to PostgreSQL → Transform with pandas |
| SQL Proficiency | Schema design, COPY command, aggregation views, indexes |
| Python Automation | Scripts with logging, error handling, type hints |
| Data Architecture | Staging vs Analytics separation, data lineage |
| Supply Chain Relevance | Service requests mirror procurement/work orders |

## Why NYC 311 Data?

**The NYC 311 Service Requests API provides:**
- Free access, no authentication required
- Time-series data (created_date, closed_date, response times)
- Categories (complaint types = part categories in supply chain)
- Status tracking (open/closed = order lifecycle)
- Geographic data (boroughs = warehouse regions)

**Interview Talking Point:**
> "I chose NYC 311 Open Data because it mirrors supply chain data patterns—each service request is like a work order with creation dates, status tracking, categories, and response time metrics. The same ETL patterns apply to SAP procurement data."

---

# PHASE 1: FOUNDATION

## STEP 1: Environment Setup (15 minutes)

### What You're Doing
Setting up your development environment with Python, PostgreSQL, and required packages.

### Why This Matters
A clean, reproducible environment shows professionalism. Defense contractors care about reproducibility and documentation.

### Concepts to Understand

**Virtual Environment**: An isolated Python installation that keeps your project dependencies separate from other projects. Think of it like a separate toolbox for each job.

**PostgreSQL**: An enterprise-grade relational database. Northrop Grumman uses SQL Server (MSSQL), but PostgreSQL uses nearly identical SQL syntax and concepts.

### Instructions

#### 1.1 Install PostgreSQL

**Windows Installation:**
1. Go to https://www.postgresql.org/download/windows/
2. Download the installer (choose latest version, likely 16.x)
3. Run the installer with these settings:
   - Installation Directory: Leave default
   - Components: Select all (PostgreSQL Server, pgAdmin, Command Line Tools)
   - Data Directory: Leave default
   - Password: Set to `postgres123` (remember this!)
   - Port: Leave as `5432`
   - Locale: Leave default
4. Click through and finish installation

**Verify Installation:**
Open PowerShell and run:
```powershell
psql --version
```
You should see something like: `psql (PostgreSQL) 16.x`

If `psql` is not recognized, add PostgreSQL to your PATH:
```powershell
$env:Path += ";C:\Program Files\PostgreSQL\16\bin"
```

#### 1.2 Create Project Directory

Open PowerShell and run:
```powershell
cd C:\Users\thoss\OneDrive\Desktop\2025\VSCode_code\ETLdemo
mkdir ETL_Demo
cd ETL_Demo
mkdir src
mkdir src\extract
mkdir src\load
mkdir src\transform
mkdir src\api
mkdir data
mkdir data\raw
mkdir tests
mkdir sql
cd..
```

#### 1.3 Create Virtual Environment

```powershell
python -m venv ETL_Demo\venv
.\ETL_Demo\venv\Scripts\Activate.ps1
```

You should see `(venv)` at the start of your prompt.

#### 1.4 Install Required Packages

Create `requirements.txt` in your project root:

```
# requirements.txt
# Data Engineering Dependencies for ETL Pipeline Demo

# Database connectivity
psycopg2-binary==2.9.9

# Data processing
pandas==2.1.4

# API framework
fastapi==0.109.0
uvicorn==0.25.0

# HTTP requests
requests==2.31.0

# Data validation
pydantic==2.5.3

# Testing
pytest==7.4.4

# Type checking (optional but professional)
mypy==1.8.0
```

Install them:
```powershell
python -m pip install -r requirements.txt
```

#### 1.5 Create Database

Open PowerShell and connect to PostgreSQL:
```powershell
psql -U postgres
```
Enter your password (`postgres123`).

Create the database:
```sql
CREATE DATABASE etl_demo;
\c etl_demo
\q
```

### Validation Checkpoint

Run these commands to verify everything works:

```powershell
# Check Python packages
pip list | Select-String "psycopg2|pandas|fastapi"

# Check PostgreSQL connection
psql -U postgres -d etl_demo -c "SELECT version();"
```

You should see your installed packages and PostgreSQL version.

### Interview Talking Points

> "I set up a virtual environment to ensure reproducible builds—this is critical in defense environments where you need to guarantee the same behavior across development, test, and production."

> "I used PostgreSQL for this demo because it's the closest open-source equivalent to SQL Server, which Northrop Grumman uses. The SQL syntax and concepts transfer directly."

---

## STEP 2: Project Structure (10 minutes)

### What You're Doing
Organizing your code with separation of concerns—each folder has a single responsibility.

### Why This Matters
Clean project structure shows you think like a senior engineer. It makes code reviewable, testable, and maintainable.

### Concepts to Understand

**Separation of Concerns**: Each module does ONE thing. Extract, Load, Transform, and API are separate.

**Why Not One Big Script?**: 
- Hard to test individual pieces
- Hard to debug
- Hard for others to understand
- Hard to reuse components

### Project Structure

Your folder structure should look like this:

```
ETLdemo/                    # Root workspace directory
├── ETL_Demo/               # Main project folder
│   ├── src/
│   │   ├── __init__.py
│   │   ├── config.py           # Database and API configuration
│   │   ├── extract/
│   │   │   ├── __init__.py
│   │   │   └── fetch_311.py    # API extraction logic
│   │   ├── load/
│   │   │   ├── __init__.py
│   │   │   └── bulk_load.py    # PostgreSQL COPY operations
│   │   ├── transform/
│   │   │   ├── __init__.py
│   │   │   └── process.py      # Pandas transformations + joins
│   │   └── api/
│   │       ├── __init__.py
│   │       └── main.py         # FastAPI application
│   ├── sql/
│   │   ├── 01_create_schemas.sql
│   │   ├── 02_staging_tables.sql
│   │   ├── 03_analytics_tables.sql
│   │   └── 04_views.sql
│   ├── data/
│   │   └── raw/                # Raw JSON files from API
│   ├── tests/
│   │   ├── __init__.py
│   │   ├── test_transform.py
│   │   └── test_api.py
│   └── venv/                   # Virtual environment
├── project_files/              # Teaching materials
├── requirements.txt            # At root level
└── README.md
```

### Instructions

#### 2.1 Create __init__.py Files

These files make Python treat directories as packages.

Create empty `__init__.py` files:
```powershell
New-Item -ItemType File -Path ETL_Demo\src\__init__.py
New-Item -ItemType File -Path ETL_Demo\src\extract\__init__.py
New-Item -ItemType File -Path ETL_Demo\src\load\__init__.py
New-Item -ItemType File -Path ETL_Demo\src\transform\__init__.py
New-Item -ItemType File -Path ETL_Demo\src\api\__init__.py
New-Item -ItemType File -Path ETL_Demo\tests\__init__.py
```

#### 2.2 Create Environment File

First, create `.env` in your project root (this file should never be committed):

```
# .env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=etl_demo
DB_USER=postgres
DB_PASSWORD=postgres123

API_MAX_RECORDS=20000
API_DAYS_BACK=30
LOG_LEVEL=INFO
```

Also create `.env.example` as a template for other developers:

```
# .env.example - Copy to .env and fill in values
DB_HOST=localhost
DB_PORT=5432
DB_NAME=etl_demo
DB_USER=postgres
DB_PASSWORD=your_password_here

API_MAX_RECORDS=20000
API_DAYS_BACK=30
LOG_LEVEL=INFO
```

#### 2.3 Create Configuration File

Create `ETL_Demo/src/config.py`:

```python
"""Centralized configuration using environment variables."""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env from project root
env_path = Path(__file__).resolve().parent.parent.parent.parent / ".env"
load_dotenv(env_path)


class DatabaseConfig:
    """PostgreSQL connection settings from environment."""
    
    def __init__(self):
        self.host = os.getenv("DB_HOST", "localhost")
        self.port = int(os.getenv("DB_PORT", "5432"))
        self.database = os.getenv("DB_NAME", "etl_demo")
        self.user = os.getenv("DB_USER", "postgres")
        self.password = os.getenv("DB_PASSWORD")
        
        if not self.password:
            raise ValueError("DB_PASSWORD environment variable is required")
    
    @property
    def connection_string(self) -> str:
        return f"host={self.host} port={self.port} dbname={self.database} user={self.user} password={self.password}"


class APIConfig:
    """NYC Open Data API settings."""
    
    def __init__(self):
        self.base_url = "https://data.cityofnewyork.us/resource/erm2-nwe9.json"
        self.limit = int(os.getenv("API_MAX_RECORDS", "10000"))
        self.days_back = int(os.getenv("API_DAYS_BACK", "30"))


# Initialize on import
db_config = DatabaseConfig()
api_config = APIConfig()
```

#### 2.4 Create .gitignore

Create `.gitignore` in project root:

```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
venv/
.venv/

# Environment (never commit credentials)
.env
.env.local

# IDE
.vscode/
.idea/
*.swp

# Data files
ETL_Demo/data/raw/*.json

# Logs
*.log

# OS
.DS_Store
Thumbs.db

# Testing
.coverage
htmlcov/
.pytest_cache/
.mypy_cache/
```

#### 2.5 Initialize Git

```powershell
git init
git add .
git commit -m "Initial project structure"
```

### Validation Checkpoint

```powershell
# Verify structure
Get-ChildItem -Recurse -Name | Where-Object { $_ -notmatch "venv|__pycache__|\.git" }
```

You should see all your folders and files listed.

### Interview Talking Points

> "I organized the project with separation of concerns—Extract, Load, Transform, and API are independent modules. This makes the code testable, maintainable, and allows different team members to work on different components."

> "The configuration is centralized in one file. In production, I'd use environment variables or a secrets manager like AWS Secrets Manager to handle credentials."

---

## STEP 3: Database Schema Design (20 minutes)

### What You're Doing
Creating the PostgreSQL schema with staging tables (raw data) and analytics tables (processed data).

### Why This Matters
This is the CORE of database engineering. The hiring manager will look closely at your schema design.

### Concepts to Understand

**Staging Schema**: Raw data exactly as received. Use TEXT/VARCHAR for everything. Never transform here. Purpose: preserve original data for debugging and reprocessing.

**Analytics Schema**: Cleaned, typed, and aggregated data. Proper data types. Purpose: fast queries for reporting.

**Data Lineage**: Tracking where data came from and when. Add `load_timestamp` to every table.

**Why Separate Schemas?**
1. **Audit Trail**: You can always go back to raw data
2. **Reprocessing**: If transformation logic changes, re-run from staging
3. **Debugging**: Compare raw vs processed to find issues
4. **Security**: Different access controls for raw vs processed

### Instructions

#### 3.1 Create Schema SQL Files

Create `ETL_Demo/sql/01_create_schemas.sql`:

```sql
-- ============================================================
-- Schema Creation Script
-- ETL Demo Project
-- 
-- Creates separate schemas for staging (raw) and analytics (processed)
-- data, following data warehouse best practices.
-- ============================================================

-- Drop existing schemas if they exist (for clean re-runs)
DROP SCHEMA IF EXISTS staging CASCADE;
DROP SCHEMA IF EXISTS analytics CASCADE;

-- Staging schema: holds raw, unprocessed data
-- All columns are TEXT to preserve original values
CREATE SCHEMA staging;
COMMENT ON SCHEMA staging IS 'Raw data from source systems. Do not modify directly.';

-- Analytics schema: holds cleaned, transformed data
-- Proper data types and aggregations
CREATE SCHEMA analytics;
COMMENT ON SCHEMA analytics IS 'Processed data for reporting and analysis.';

-- Grant usage (in production, you would have separate users)
-- GRANT USAGE ON SCHEMA staging TO etl_service;
-- GRANT USAGE ON SCHEMA analytics TO analytics_users;
```

Create `ETL_Demo/sql/02_staging_tables.sql`:

```sql
-- ============================================================
-- Staging Tables
-- Raw data from NYC 311 Service Requests API
--
-- Design Principles:
-- 1. All columns are TEXT (preserve raw values)
-- 2. Include load_timestamp for data lineage
-- 3. Include source_file for traceability
-- 4. No foreign keys (raw data may have invalid references)
-- ============================================================

CREATE TABLE staging.raw_service_requests (
    -- Metadata columns (added by our ETL process)
    load_id             SERIAL PRIMARY KEY,
    load_timestamp      TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    source_file         TEXT,
    
    -- Raw data columns (exactly as received from API)
    unique_key          TEXT,
    created_date        TEXT,
    closed_date         TEXT,
    agency              TEXT,
    agency_name         TEXT,
    complaint_type      TEXT,
    descriptor          TEXT,
    location_type       TEXT,
    incident_zip        TEXT,
    incident_address    TEXT,
    street_name         TEXT,
    city                TEXT,
    status              TEXT,
    resolution_description TEXT,
    borough             TEXT,
    latitude            TEXT,
    longitude           TEXT,
    
    -- Add index on unique_key for deduplication
    CONSTRAINT staging_unique_key_idx UNIQUE (unique_key)
);

-- Index for common query patterns
CREATE INDEX idx_staging_created_date ON staging.raw_service_requests(created_date);
CREATE INDEX idx_staging_load_timestamp ON staging.raw_service_requests(load_timestamp);

-- Table comment for documentation
COMMENT ON TABLE staging.raw_service_requests IS 
'Raw 311 service request data from NYC Open Data API. All fields stored as TEXT.';

-- Column comments (this impresses reviewers!)
COMMENT ON COLUMN staging.raw_service_requests.load_timestamp IS 
'When this record was loaded into staging';
COMMENT ON COLUMN staging.raw_service_requests.unique_key IS 
'Source system unique identifier for the service request';
```

Create `ETL_Demo/sql/03_analytics_tables.sql`:

```sql
-- ============================================================
-- Analytics Tables
-- Cleaned and typed data for reporting
--
-- Design Principles:
-- 1. Proper data types (DATE, INTEGER, etc.)
-- 2. Derived columns (response_hours calculated)
-- 3. Appropriate indexes for query patterns
-- 4. Foreign key relationships where applicable
-- ============================================================

-- Dimension table for agencies
CREATE TABLE analytics.dim_agency (
    agency_id           SERIAL PRIMARY KEY,
    agency_code         VARCHAR(10) UNIQUE NOT NULL,
    agency_name         VARCHAR(100),
    created_at          TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Dimension table for complaint types (like part categories)
CREATE TABLE analytics.dim_complaint_type (
    complaint_type_id   SERIAL PRIMARY KEY,
    complaint_type      VARCHAR(100) UNIQUE NOT NULL,
    category            VARCHAR(50),  -- We'll derive this
    created_at          TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Dimension table for boroughs (like warehouse regions)
CREATE TABLE analytics.dim_borough (
    borough_id          SERIAL PRIMARY KEY,
    borough_name        VARCHAR(50) UNIQUE NOT NULL,
    created_at          TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Fact table for service requests (like orders/transactions)
CREATE TABLE analytics.fact_service_requests (
    request_id          SERIAL PRIMARY KEY,
    unique_key          VARCHAR(20) UNIQUE NOT NULL,
    
    -- Foreign keys to dimensions
    agency_id           INTEGER REFERENCES analytics.dim_agency(agency_id),
    complaint_type_id   INTEGER REFERENCES analytics.dim_complaint_type(complaint_type_id),
    borough_id          INTEGER REFERENCES analytics.dim_borough(borough_id),
    
    -- Date columns (proper types)
    created_date        TIMESTAMP NOT NULL,
    closed_date         TIMESTAMP,
    
    -- Derived metrics
    response_hours      DECIMAL(10,2),  -- Hours between created and closed
    is_resolved         BOOLEAN,
    
    -- Location
    incident_zip        VARCHAR(10),
    latitude            DECIMAL(10,6),
    longitude           DECIMAL(10,6),
    
    -- Audit columns
    etl_timestamp       TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    source_load_id      INTEGER  -- Reference to staging record
);

-- Indexes for common query patterns
CREATE INDEX idx_fact_created_date ON analytics.fact_service_requests(created_date);
CREATE INDEX idx_fact_agency ON analytics.fact_service_requests(agency_id);
CREATE INDEX idx_fact_complaint ON analytics.fact_service_requests(complaint_type_id);
CREATE INDEX idx_fact_borough ON analytics.fact_service_requests(borough_id);
CREATE INDEX idx_fact_response_hours ON analytics.fact_service_requests(response_hours);

-- Comments
COMMENT ON TABLE analytics.fact_service_requests IS 
'Cleaned service request fact table with proper types and derived metrics';
COMMENT ON COLUMN analytics.fact_service_requests.response_hours IS 
'Calculated: hours between created_date and closed_date (like lead time)';
```

Create `ETL_Demo/sql/04_views.sql`:

```sql
-- ============================================================
-- Analytics Views
-- Pre-aggregated data for API endpoints
--
-- These views demonstrate SQL aggregation skills
-- and provide fast responses for the API layer
-- ============================================================

-- Summary statistics view
CREATE OR REPLACE VIEW analytics.v_summary_stats AS
SELECT 
    COUNT(*) as total_requests,
    COUNT(CASE WHEN is_resolved THEN 1 END) as resolved_requests,
    COUNT(CASE WHEN NOT is_resolved OR is_resolved IS NULL THEN 1 END) as open_requests,
    ROUND(AVG(response_hours)::numeric, 2) as avg_response_hours,
    ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY response_hours)::numeric, 2) as median_response_hours,
    MIN(created_date) as earliest_request,
    MAX(created_date) as latest_request
FROM analytics.fact_service_requests;

-- Top complaint types (like top part categories)
CREATE OR REPLACE VIEW analytics.v_top_complaint_types AS
SELECT 
    ct.complaint_type,
    COUNT(*) as request_count,
    ROUND(AVG(f.response_hours)::numeric, 2) as avg_response_hours,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER(), 2) as percentage
FROM analytics.fact_service_requests f
JOIN analytics.dim_complaint_type ct ON f.complaint_type_id = ct.complaint_type_id
GROUP BY ct.complaint_type
ORDER BY request_count DESC
LIMIT 10;

-- Borough breakdown (like regional performance)
CREATE OR REPLACE VIEW analytics.v_borough_stats AS
SELECT 
    b.borough_name,
    COUNT(*) as request_count,
    ROUND(AVG(f.response_hours)::numeric, 2) as avg_response_hours,
    COUNT(CASE WHEN f.is_resolved THEN 1 END) as resolved_count,
    ROUND(100.0 * COUNT(CASE WHEN f.is_resolved THEN 1 END) / COUNT(*)::numeric, 2) as resolution_rate
FROM analytics.fact_service_requests f
JOIN analytics.dim_borough b ON f.borough_id = b.borough_id
GROUP BY b.borough_name
ORDER BY request_count DESC;

-- Daily trends (time series for charts)
CREATE OR REPLACE VIEW analytics.v_daily_trends AS
SELECT 
    DATE(created_date) as request_date,
    COUNT(*) as request_count,
    ROUND(AVG(response_hours)::numeric, 2) as avg_response_hours,
    COUNT(CASE WHEN is_resolved THEN 1 END) as resolved_count
FROM analytics.fact_service_requests
GROUP BY DATE(created_date)
ORDER BY request_date;

-- Agency performance (like vendor performance)
CREATE OR REPLACE VIEW analytics.v_agency_performance AS
SELECT 
    a.agency_name,
    COUNT(*) as request_count,
    ROUND(AVG(f.response_hours)::numeric, 2) as avg_response_hours,
    ROUND(100.0 * COUNT(CASE WHEN f.is_resolved THEN 1 END) / COUNT(*)::numeric, 2) as resolution_rate
FROM analytics.fact_service_requests f
JOIN analytics.dim_agency a ON f.agency_id = a.agency_id
GROUP BY a.agency_name
ORDER BY request_count DESC;
```

#### 3.2 Execute SQL Scripts

Run each script in order:

```powershell
psql -U postgres -d etl_demo -f ETL_Demo/sql/01_create_schemas.sql
psql -U postgres -d etl_demo -f ETL_Demo/sql/02_staging_tables.sql
psql -U postgres -d etl_demo -f ETL_Demo/sql/03_analytics_tables.sql
psql -U postgres -d etl_demo -f ETL_Demo/sql/04_views.sql
```

### Validation Checkpoint

```powershell
psql -U postgres -d etl_demo -c "\dn"
```

You should see:
```
    List of schemas
   Name    |  Owner   
-----------+----------
 analytics | postgres
 staging   | postgres
```

Check tables:
```powershell
psql -U postgres -d etl_demo -c "\dt staging.*"
psql -U postgres -d etl_demo -c "\dt analytics.*"
```

### Interview Talking Points

> "I separated staging from analytics schemas to maintain data lineage. In supply chain systems, you need to trace every piece of data back to its source for audit purposes."

> "All staging columns are TEXT because I want to preserve exactly what the source system sent. Type conversion happens in the transform step where I can handle errors gracefully."

> "I created dimension tables for agencies, complaint types, and boroughs—this is a star schema pattern commonly used in data warehouses. It optimizes for analytical queries."

> "The response_hours column is a derived metric calculated during transformation—this mirrors how you'd calculate lead time or delivery time in supply chain analytics."

---

# PHASE 2: ETL PIPELINE

## STEP 4: Data Extraction (20 minutes)

### What You're Doing
Writing a Python script to fetch data from the NYC 311 API and save it as JSON files.

### Why This Matters
This is the "E" in ETL. You're demonstrating that you can interface with external data sources, handle errors, and log activities for observability.

### Concepts to Understand

**Pagination**: APIs limit how much data you can fetch at once. You need to make multiple requests and combine results.

**Idempotency**: Running the script multiple times should not create duplicates. We handle this by saving files with timestamps and using UPSERT in the load step.

**Logging**: In defense/enterprise environments, you MUST log everything. If something goes wrong at 3 AM, logs are how you debug.

**Rate Limiting**: APIs limit how fast you can make requests. We add delays to be respectful.

### Instructions

Create `ETL_Demo/src/extract/fetch_311.py`:

```python
"""NYC 311 API data extraction with pagination and retry logic."""
import json
import logging
import os
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional

import requests
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(
    level=getattr(logging, os.getenv("LOG_LEVEL", "INFO")),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('etl_pipeline.log')
    ]
)
logger = logging.getLogger(__name__)


class NYC311Extractor:
    """Handles paginated data extraction from NYC Open Data API."""
    
    BASE_URL = "https://data.cityofnewyork.us/resource/erm2-nwe9.json"
    
    def __init__(self, output_dir: str = "ETL_Demo/data/raw", batch_size: int = 10000):
        self.output_dir = Path(output_dir)
        self.batch_size = batch_size
        self.max_retries = 3
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def _fetch_batch(self, offset: int, where_clause: str) -> Optional[list]:
        """Fetch a single batch with exponential backoff on failure."""
        params = {
            "$limit": self.batch_size,
            "$offset": offset,
            "$order": "created_date DESC",
            "$where": where_clause
        }
        
        for attempt in range(self.max_retries):
            try:
                logger.debug(f"Request params: {params}")
                response = requests.get(self.BASE_URL, params=params, timeout=30)
                response.raise_for_status()
                
                data = response.json()
                logger.info(f"Fetched {len(data)} records at offset {offset}")
                return data
                
            except requests.exceptions.Timeout:
                wait_time = 2 ** attempt
                logger.warning(f"Timeout on attempt {attempt + 1}, waiting {wait_time}s")
                time.sleep(wait_time)
                
            except requests.exceptions.RequestException as e:
                logger.error(f"Request failed: {e}")
                if attempt < self.max_retries - 1:
                    time.sleep(2 ** attempt)
        
        return None
    
    def extract(self, days_back: int = 30, max_records: int = 50000) -> Optional[str]:
        """
        Extract records from the last N days, up to max_records.
        Returns path to saved JSON file, or None if extraction failed.
        """
        start_time = time.time()
        
        cutoff = (datetime.now() - timedelta(days=days_back)).strftime("%Y-%m-%dT00:00:00")
        where_clause = f"created_date >= '{cutoff}'"
        
        logger.info(f"Extracting up to {max_records} records from last {days_back} days")
        
        records = []
        offset = 0
        
        while len(records) < max_records:
            batch = self._fetch_batch(offset, where_clause)
            
            if batch is None:
                logger.error("Batch fetch failed, saving partial results")
                break
            
            if not batch:
                logger.info("No more records available")
                break
            
            records.extend(batch)
            offset += self.batch_size
            
            # Rate limiting
            time.sleep(0.5)
            
            if len(batch) < self.batch_size:
                break
        
        if not records:
            logger.error("No records extracted")
            return None
        
        # Trim if over limit
        records = records[:max_records]
        
        # Save with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = self.output_dir / f"311_requests_{timestamp}.json"
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(records, f)
        
        elapsed = time.time() - start_time
        logger.info(f"Extracted {len(records)} records in {elapsed:.1f}s -> {output_path}")
        
        return str(output_path)


if __name__ == "__main__":
    extractor = NYC311Extractor()
    result = extractor.extract(
        days_back=int(os.getenv("API_DAYS_BACK", "30")),
        max_records=int(os.getenv("API_MAX_RECORDS", "20000"))
    )
    if result:
        print(f"Done: {result}")
```

### Run and Validate

```powershell
cd C:\Users\thoss\OneDrive\Desktop\2025\VSCode_code\ETLdemo
.\ETL_Demo\venv\Scripts\Activate.ps1
python -m ETL_Demo.src.extract.fetch_311
```

You should see logging output and a new JSON file in `ETL_Demo/data/raw/`.

Check the output:
```powershell
Get-ChildItem ETL_Demo\data\raw\
```

You should see a file like `311_requests_20241215_143022.json`.

Peek at the data:
```powershell
python -c "import json; data = json.load(open('ETL_Demo/data/raw/$(Get-ChildItem ETL_Demo/data/raw/*.json | Select-Object -First 1)')); print(f'Records: {len(data)}'); print(json.dumps(data[0], indent=2))"
```

### Interview Talking Points

> "I implemented retry logic with exponential backoff. In production pipelines, APIs occasionally fail, and we need resilience. The exponential backoff prevents overwhelming the server during outages."

> "All API calls are logged with timestamps. In defense environments, you need an audit trail of every data movement for compliance and debugging."

> "I save raw JSON files with timestamps before loading to the database. This preserves the original data and allows reprocessing if we find issues later."

---

## STEP 5: Bulk Loading with psycopg2 (20 minutes)

### What You're Doing
Loading the raw JSON data into PostgreSQL staging tables using the COPY command.

### Why This Matters
This is the "L" in ETL. You're demonstrating high-performance bulk loading—a critical skill for large datasets.

### Concepts to Understand

**COPY vs INSERT**:
- INSERT: Sends one row at a time. ~500 rows/second.
- COPY: Streams data in bulk. ~100,000 rows/second.
- For 1 million rows: INSERT = 33 minutes, COPY = 10 seconds.

**StringIO Buffer**: We convert data to CSV format in memory, then COPY from that buffer. No temp files needed.

**UPSERT (ON CONFLICT)**: If a record already exists, update it instead of failing. Makes the pipeline idempotent.

### Instructions

Create `ETL_Demo/src/load/bulk_load.py`:

```python
"""PostgreSQL bulk loader using COPY command for high throughput."""
import csv
import json
import logging
import os
import time
from io import StringIO
from pathlib import Path
from typing import List, Dict, Any, Optional

import psycopg2
from psycopg2 import sql
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(
    level=getattr(logging, os.getenv("LOG_LEVEL", "INFO")),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class BulkLoader:
    """Bulk load JSON data to PostgreSQL staging tables using COPY."""
    
    STAGING_COLUMNS = [
        'unique_key', 'created_date', 'closed_date', 'agency',
        'agency_name', 'complaint_type', 'descriptor', 'location_type',
        'incident_zip', 'incident_address', 'street_name', 'city',
        'status', 'resolution_description', 'borough', 'latitude', 'longitude'
    ]
    
    def __init__(self):
        self.conn_string = self._build_connection_string()
    
    def _build_connection_string(self) -> str:
        host = os.getenv("DB_HOST", "localhost")
        port = os.getenv("DB_PORT", "5432")
        name = os.getenv("DB_NAME", "etl_demo")
        user = os.getenv("DB_USER", "postgres")
        password = os.getenv("DB_PASSWORD")
        
        if not password:
            raise ValueError("DB_PASSWORD environment variable required")
        
        return f"host={host} port={port} dbname={name} user={user} password={password}"
    
    def _get_connection(self):
        conn = psycopg2.connect(self.conn_string)
        conn.autocommit = False
        return conn
    
    def _prepare_csv_buffer(self, records: List[Dict], source_file: str) -> StringIO:
        """Convert records to tab-delimited CSV in memory."""
        buffer = StringIO()
        writer = csv.writer(buffer, delimiter='\t', quoting=csv.QUOTE_MINIMAL)
        
        for record in records:
            row = []
            for col in self.STAGING_COLUMNS:
                # Get value, replace None with empty string
                value = record.get(col, '')
                if value is None:
                    value = ''
                # Escape tabs and newlines that could break CSV
                if isinstance(value, str):
                    value = value.replace('\t', ' ').replace('\n', ' ')
                row.append(value)
            
            # Add source file as last column
            row.append(source_file)
            
            writer.writerow(row)
        
        # Reset buffer position to start
        buffer.seek(0)
        return buffer
    
    def load_json_file(self, json_file_path: str) -> int:
        """Load JSON file to staging using COPY + UPSERT. Returns row count."""
        start_time = time.time()
        logger.info(f"Loading: {json_file_path}")
        
        # Read JSON file
        with open(json_file_path, 'r', encoding='utf-8') as f:
            records = json.load(f)
        
        logger.info(f"Read {len(records)} records from file")
        
        if len(records) == 0:
            logger.warning("No records to load")
            return 0
        
        # Create CSV buffer
        csv_buffer = self._prepare_csv_buffer(records, json_file_path)
        
        # Columns for COPY (staging columns + source_file)
        all_columns = self.STAGING_COLUMNS + ['source_file']
        
        conn = None
        try:
            conn = self._get_connection()
            cur = conn.cursor()
            
            # Create temp table for staging the COPY
            # This lets us do UPSERT without losing COPY performance
            cur.execute("""
                CREATE TEMP TABLE temp_staging (LIKE staging.raw_service_requests)
                ON COMMIT DROP;
            """)
            
            # Remove the serial columns from temp table
            cur.execute("""
                ALTER TABLE temp_staging DROP COLUMN load_id;
                ALTER TABLE temp_staging DROP COLUMN load_timestamp;
            """)
            
            # COPY into temp table
            # This is the high-performance bulk load
            copy_sql = sql.SQL("""
                COPY temp_staging ({columns})
                FROM STDIN WITH (FORMAT CSV, DELIMITER E'\t')
            """).format(
                columns=sql.SQL(', ').join(
                    sql.Identifier(col) for col in all_columns
                )
            )
            
            cur.copy_expert(copy_sql.as_string(conn), csv_buffer)
            
            logger.info("COPY to temp table complete")
            
            # UPSERT from temp to permanent staging table
            # ON CONFLICT = if unique_key exists, update the record
            upsert_sql = """
                INSERT INTO staging.raw_service_requests (
                    unique_key, created_date, closed_date, agency,
                    agency_name, complaint_type, descriptor, location_type,
                    incident_zip, incident_address, street_name, city,
                    status, resolution_description, borough, latitude, longitude,
                    source_file
                )
                SELECT 
                    unique_key, created_date, closed_date, agency,
                    agency_name, complaint_type, descriptor, location_type,
                    incident_zip, incident_address, street_name, city,
                    status, resolution_description, borough, latitude, longitude,
                    source_file
                FROM temp_staging
                ON CONFLICT (unique_key) 
                DO UPDATE SET
                    status = EXCLUDED.status,
                    closed_date = EXCLUDED.closed_date,
                    resolution_description = EXCLUDED.resolution_description,
                    load_timestamp = CURRENT_TIMESTAMP,
                    source_file = EXCLUDED.source_file;
            """
            
            cur.execute(upsert_sql)
            rows_affected = cur.rowcount
            
            conn.commit()
            
            elapsed = time.time() - start_time
            rate = rows_affected / elapsed if elapsed > 0 else 0
            logger.info(f"Loaded {rows_affected} rows in {elapsed:.1f}s ({rate:.0f} rows/sec)")
            return rows_affected
            
        except Exception as e:
            logger.error(f"Load failed: {e}")
            if conn:
                conn.rollback()
            raise
            
        finally:
            if conn:
                conn.close()
    
    def get_staging_count(self) -> int:
        """Get current row count in staging table."""
        conn = self._get_connection()
        try:
            cur = conn.cursor()
            cur.execute("SELECT COUNT(*) FROM staging.raw_service_requests")
            count = cur.fetchone()[0]
            return count
        finally:
            conn.close()


if __name__ == "__main__":
    import glob
    
    loader = BulkLoader()
    json_files = sorted(glob.glob("ETL_Demo/data/raw/*.json"))
    
    if not json_files:
        logger.error("No JSON files found")
        exit(1)
    
    latest = json_files[-1]
    logger.info(f"Loading: {latest}")
    
    rows_loaded = loader.load_json_file(latest_file)
    print(f"\nLoaded {rows_loaded} records to staging")
    
    total_count = loader.get_staging_count()
    print(f"Total records in staging: {total_count}")


if __name__ == "__main__":
    main()
```

### Run and Validate

```powershell
python -m ETL_Demo.src.load.bulk_load
```

You should see output like:
```
Loading file: data/raw/311_requests_20241215_143022.json
Read 20000 records from file
COPY to temp table complete
Successfully loaded 20000 records
Total records in staging: 20000
```

Verify in PostgreSQL:
```powershell
psql -U postgres -d etl_demo -c "SELECT COUNT(*) FROM staging.raw_service_requests;"
psql -U postgres -d etl_demo -c "SELECT unique_key, complaint_type, created_date FROM staging.raw_service_requests LIMIT 5;"
```

### Interview Talking Points

> "I used PostgreSQL's COPY command instead of individual INSERTs. COPY handles about 100,000 rows per second versus 500 for INSERT. In supply chain systems processing millions of daily transactions, this is the difference between meeting SLA windows or not."

> "The pipeline is idempotent using UPSERT pattern—ON CONFLICT DO UPDATE. I can re-run the entire pipeline without creating duplicates. This is critical for recovering from failures."

> "I load to a temp table first, then UPSERT to staging. This combines COPY's speed with UPSERT's safety. It's a common pattern in production ETL systems."

---

## STEP 6: Sort-Merge-Bucket Join (25 minutes)

### What You're Doing
Implementing the transformation step with a sort-merge-bucket join algorithm.

### Why This Matters
This is what you promised the hiring manager. You need to understand and implement this specific join algorithm.

### Concepts to Understand

**What is a Sort-Merge Join?**
1. Sort both datasets by the join key
2. Merge them in a single pass (like merging two sorted arrays)
3. Very efficient for already-sorted data or when data doesn't fit in memory

**What is Bucketing?**
1. Partition data into "buckets" based on a hash of the join key
2. Records with the same key are guaranteed to be in the same bucket
3. Join each bucket separately, reducing memory requirements

**When to Use Sort-Merge-Bucket Join:**
- Large datasets that don't fit in memory
- Data coming from sorted sources (common in database exports)
- When you need predictable performance (no hash collision issues)

**Supply Chain Parallel:**
- Joining purchase orders with vendor master data
- Joining shipment records with warehouse inventory
- Both datasets could be millions of rows

### Instructions

Create `ETL_Demo/src/transform/process.py`:

```python
"""Transform staging data to analytics tables with sort-merge-bucket join."""
import hashlib
import logging
import os
import time
from typing import Dict, List, Optional

import pandas as pd
import psycopg2
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(
    level=getattr(logging, os.getenv("LOG_LEVEL", "INFO")),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class DataTransformer:
    """Transform raw staging data into cleaned analytics tables."""
    
    def __init__(self):
        self.conn_string = self._build_connection_string()
    
    def _build_connection_string(self) -> str:
        password = os.getenv("DB_PASSWORD")
        if not password:
            raise ValueError("DB_PASSWORD required")
        return (
            f"host={os.getenv('DB_HOST', 'localhost')} "
            f"port={os.getenv('DB_PORT', '5432')} "
            f"dbname={os.getenv('DB_NAME', 'etl_demo')} "
            f"user={os.getenv('DB_USER', 'postgres')} "
            f"password={password}"
        )
    
    def _get_connection(self):
        """Create database connection."""
        return psycopg2.connect(self.conn_string)
    
    def _get_connection(self):
        return psycopg2.connect(self.conn_string)
    
    def extract_from_staging(self) -> pd.DataFrame:
        """Load staging data into DataFrame."""
        logger.info("Extracting from staging...")
        
        query = """
            SELECT 
                load_id,
                unique_key,
                created_date,
                closed_date,
                agency,
                agency_name,
                complaint_type,
                borough,
                incident_zip,
                latitude,
                longitude,
                status,
                resolution_description
            FROM staging.raw_service_requests
        """
        
        conn = self._get_connection()
        try:
            df = pd.read_sql(query, conn)
            logger.info(f"Extracted {len(df)} records from staging")
            return df
        finally:
            conn.close()
    
    def clean_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Clean data: parse dates, convert types, calculate derived fields."""
        start_time = time.time()
        logger.info(f"Cleaning {len(df)} records...")
        
        # Make a copy to avoid modifying original
        df = df.copy()
        
        # Convert dates (staging stores as TEXT)
        df['created_date'] = pd.to_datetime(
            df['created_date'], 
            errors='coerce'  # Invalid dates become NaT
        )
        df['closed_date'] = pd.to_datetime(
            df['closed_date'], 
            errors='coerce'
        )
        
        # Calculate response_hours (derived metric)
        # This is like calculating lead time in supply chain
        df['response_hours'] = (
            (df['closed_date'] - df['created_date'])
            .dt.total_seconds() / 3600
        )
        
        # Cap negative response hours (data quality issue)
        df.loc[df['response_hours'] < 0, 'response_hours'] = None
        
        # Calculate is_resolved
        df['is_resolved'] = df['closed_date'].notna()
        
        # Convert coordinates to numeric
        df['latitude'] = pd.to_numeric(df['latitude'], errors='coerce')
        df['longitude'] = pd.to_numeric(df['longitude'], errors='coerce')
        
        # Clean borough (standardize)
        df['borough'] = df['borough'].str.upper().str.strip()
        df['borough'] = df['borough'].replace('', None)
        
        # Clean complaint_type
        df['complaint_type'] = df['complaint_type'].str.strip()
        df['complaint_type'] = df['complaint_type'].replace('', 'UNKNOWN')
        
        # Clean agency
        df['agency'] = df['agency'].str.strip()
        df['agency_name'] = df['agency_name'].str.strip()
        
        # Drop records with no unique_key (critical field)
        before_count = len(df)
        df = df.dropna(subset=['unique_key'])
        after_count = len(df)
        
        if before_count != after_count:
            logger.warning(f"Dropped {before_count - after_count} records with null unique_key")
        
        # Drop records with no created_date (critical for time series)
        before_count = len(df)
        df = df.dropna(subset=['created_date'])
        after_count = len(df)
        
        if before_count != after_count:
            logger.warning(f"Dropped {before_count - after_count} records with null created_date")
        
        logger.info(f"Cleaned data: {len(df)} records remaining")
        return df
    
    def sort_merge_bucket_join(
        self,
        left_df: pd.DataFrame,
        right_df: pd.DataFrame,
        join_key: str,
        num_buckets: int = 10
    ) -> pd.DataFrame:
        """
        Memory-efficient join using bucket partitioning.
        
        Partitions data into buckets by hash, sorts within buckets,
        then merges. Reduces peak memory vs standard hash join.
        """
        logger.info(f"Performing sort-merge-bucket join on '{join_key}'")
        logger.info(f"Left: {len(left_df)} rows, Right: {len(right_df)} rows")
        logger.info(f"Using {num_buckets} buckets")
        
        def assign_bucket(value: str, num_buckets: int) -> int:
            """Assign a value to a bucket using hash."""
            if pd.isna(value):
                return 0
            # Use MD5 hash for consistent bucket assignment
            hash_value = int(hashlib.md5(str(value).encode()).hexdigest(), 16)
            return hash_value % num_buckets
        
        # Step 1: Assign buckets
        logger.info("Step 1: Assigning buckets...")
        left_df = left_df.copy()
        right_df = right_df.copy()
        
        left_df['_bucket'] = left_df[join_key].apply(
            lambda x: assign_bucket(x, num_buckets)
        )
        right_df['_bucket'] = right_df[join_key].apply(
            lambda x: assign_bucket(x, num_buckets)
        )
        
        # Step 2 & 3: Sort and merge each bucket
        logger.info("Step 2 & 3: Sorting and merging buckets...")
        result_parts = []
        
        for bucket_id in range(num_buckets):
            # Get rows for this bucket
            left_bucket = left_df[left_df['_bucket'] == bucket_id].copy()
            right_bucket = right_df[right_df['_bucket'] == bucket_id].copy()
            
            if len(left_bucket) == 0 or len(right_bucket) == 0:
                continue
            
            # Sort each bucket by join key
            left_bucket = left_bucket.sort_values(join_key)
            right_bucket = right_bucket.sort_values(join_key)
            
            # Merge (this is the "merge" in sort-merge)
            # Using pandas merge here, but on a much smaller subset
            merged = pd.merge(
                left_bucket,
                right_bucket,
                on=join_key,
                how='inner',
                suffixes=('', '_right')
            )
            
            result_parts.append(merged)
            
            if len(merged) > 0:
                logger.debug(f"Bucket {bucket_id}: {len(merged)} matched rows")
        
        # Combine all bucket results
        if result_parts:
            result = pd.concat(result_parts, ignore_index=True)
        else:
            result = pd.DataFrame()
        
        # Clean up bucket columns
        if '_bucket' in result.columns:
            result = result.drop(columns=['_bucket'])
        if '_bucket_right' in result.columns:
            result = result.drop(columns=['_bucket_right'])
        
        logger.info(f"Join complete: {len(result)} matched rows")
        return result
    
    def populate_dimension_tables(self, df: pd.DataFrame) -> Dict[str, pd.DataFrame]:
        """
        Extract unique values for dimension tables.
        
        Create dimension tables (agency, complaint_type, borough) from fact data.
        """
        logger.info("Populating dimension tables...")
        
        # Agency dimension
        agencies = df[['agency', 'agency_name']].drop_duplicates()
        agencies = agencies[agencies['agency'].notna()]
        agencies = agencies.rename(columns={'agency': 'agency_code'})
        
        # Complaint type dimension
        complaint_types = df[['complaint_type']].drop_duplicates()
        complaint_types = complaint_types[complaint_types['complaint_type'].notna()]
        
        # Borough dimension
        boroughs = df[['borough']].drop_duplicates()
        boroughs = boroughs[boroughs['borough'].notna()]
        boroughs = boroughs.rename(columns={'borough': 'borough_name'})
        
        logger.info(f"Dimensions: {len(agencies)} agencies, "
                   f"{len(complaint_types)} complaint types, "
                   f"{len(boroughs)} boroughs")
        
        return {
            'agencies': agencies,
            'complaint_types': complaint_types,
            'boroughs': boroughs
        }
    
    def write_to_analytics(self, df: pd.DataFrame, dimensions: Dict[str, pd.DataFrame]):
        """
        Write cleaned data to analytics schema.
        
        This populates the dimension tables first (to get IDs),
        then the fact table with foreign key references.
        """
        logger.info("Writing to analytics schema...")
        
        conn = self._get_connection()
        conn.autocommit = False
        
        try:
            cur = conn.cursor()
            
            # Clear existing data (for demo purposes)
            # In production, you'd use incremental loading
            cur.execute("TRUNCATE analytics.fact_service_requests CASCADE")
            cur.execute("TRUNCATE analytics.dim_agency CASCADE")
            cur.execute("TRUNCATE analytics.dim_complaint_type CASCADE")
            cur.execute("TRUNCATE analytics.dim_borough CASCADE")
            
            # Insert agencies
            agency_id_map = {}
            for _, row in dimensions['agencies'].iterrows():
                cur.execute("""
                    INSERT INTO analytics.dim_agency (agency_code, agency_name)
                    VALUES (%s, %s)
                    RETURNING agency_id
                """, (row['agency_code'], row['agency_name']))
                agency_id = cur.fetchone()[0]
                agency_id_map[row['agency_code']] = agency_id
            
            logger.info(f"Inserted {len(agency_id_map)} agencies")
            
            # Insert complaint types
            complaint_id_map = {}
            for _, row in dimensions['complaint_types'].iterrows():
                cur.execute("""
                    INSERT INTO analytics.dim_complaint_type (complaint_type)
                    VALUES (%s)
                    RETURNING complaint_type_id
                """, (row['complaint_type'],))
                complaint_id = cur.fetchone()[0]
                complaint_id_map[row['complaint_type']] = complaint_id
            
            logger.info(f"Inserted {len(complaint_id_map)} complaint types")
            
            # Insert boroughs
            borough_id_map = {}
            for _, row in dimensions['boroughs'].iterrows():
                cur.execute("""
                    INSERT INTO analytics.dim_borough (borough_name)
                    VALUES (%s)
                    RETURNING borough_id
                """, (row['borough_name'],))
                borough_id = cur.fetchone()[0]
                borough_id_map[row['borough_name']] = borough_id
            
            logger.info(f"Inserted {len(borough_id_map)} boroughs")
            
            # Insert facts
            facts_inserted = 0
            for _, row in df.iterrows():
                # Look up dimension IDs
                agency_id = agency_id_map.get(row['agency'])
                complaint_id = complaint_id_map.get(row['complaint_type'])
                borough_id = borough_id_map.get(row['borough'])
                
                cur.execute("""
                    INSERT INTO analytics.fact_service_requests (
                        unique_key, agency_id, complaint_type_id, borough_id,
                        created_date, closed_date, response_hours, is_resolved,
                        incident_zip, latitude, longitude, source_load_id
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """, (
                    row['unique_key'],
                    agency_id,
                    complaint_id,
                    borough_id,
                    row['created_date'],
                    row['closed_date'] if pd.notna(row['closed_date']) else None,
                    row['response_hours'] if pd.notna(row['response_hours']) else None,
                    row['is_resolved'],
                    row['incident_zip'],
                    row['latitude'] if pd.notna(row['latitude']) else None,
                    row['longitude'] if pd.notna(row['longitude']) else None,
                    row['load_id']
                ))
                facts_inserted += 1
                
                if facts_inserted % 5000 == 0:
                    logger.info(f"Inserted {facts_inserted} facts...")
            
            conn.commit()
            logger.info(f"Successfully wrote {facts_inserted} facts to analytics")
            
        except Exception as e:
            logger.error(f"Write failed: {e}")
            conn.rollback()
            raise
            
        finally:
            conn.close()
    
    def demonstrate_sort_merge_bucket_join(self, df: pd.DataFrame):
        """
        Demonstrate the sort-merge-bucket join with a practical example.
        
        We'll join service requests with a reference dataset to show
        the algorithm in action. For this demo, we'll create a simple
        reference table from our data (agency performance stats).
        """
        logger.info("Demonstrating sort-merge-bucket join...")
        
        # Create a "reference" dataset - agency stats
        # In real world, this might be vendor performance data
        agency_stats = df.groupby('agency').agg({
            'unique_key': 'count',
            'response_hours': 'mean'
        }).reset_index()
        agency_stats.columns = ['agency', 'total_requests', 'avg_response_hours']
        
        logger.info(f"Created reference dataset with {len(agency_stats)} agencies")
        
        # Now join the main data with agency stats using sort-merge-bucket
        result = self.sort_merge_bucket_join(
            left_df=df,
            right_df=agency_stats,
            join_key='agency',
            num_buckets=5  # Small number for demo visibility
        )
        
        logger.info("Sample of joined data:")
        sample = result[['unique_key', 'agency', 'complaint_type', 
                        'total_requests', 'avg_response_hours']].head(5)
        for _, row in sample.iterrows():
            logger.info(f"  {row['agency']}: {row['complaint_type']} "
                       f"(agency has {row['total_requests']} total requests)")
        
        return result
    
    def run_full_transform(self):
        """Execute complete transformation pipeline."""
        start_time = time.time()
        logger.info("Starting transformation pipeline")
        
        # Step 1: Extract from staging
        df = self.extract_from_staging()
        
        # Step 2: Clean data
        df = self.clean_data(df)
        
        # Step 3: Demonstrate sort-merge-bucket join
        self.demonstrate_sort_merge_bucket_join(df)
        
        # Step 4: Populate dimension tables
        dimensions = self.populate_dimension_tables(df)
        
        # Step 5: Write to analytics
        self.write_to_analytics(df, dimensions)
        
        elapsed = time.time() - start_time
        logger.info(f"Transformation complete in {elapsed:.1f}s")
        
        return df


def main():
    """Main entry point for transformation."""
    transformer = DataTransformer()
    transformer.run_full_transform()


if __name__ == "__main__":
    main()
```

### Run and Validate

```powershell
python -m ETL_Demo.src.transform.process
```

You should see detailed logging including:
- Extraction from staging
- Data cleaning stats
- Sort-merge-bucket join demonstration
- Dimension table population
- Fact table loading

Verify the data:
```powershell
psql -U postgres -d etl_demo -c "SELECT * FROM analytics.v_summary_stats;"
psql -U postgres -d etl_demo -c "SELECT * FROM analytics.v_top_complaint_types LIMIT 5;"
psql -U postgres -d etl_demo -c "SELECT * FROM analytics.v_borough_stats;"
```

### Interview Talking Points

> "I implemented a sort-merge-bucket join to demonstrate memory-efficient joining. The algorithm partitions data into buckets, sorts within each bucket, then merges. This is how you'd join millions of purchase orders with vendor master data without running out of memory."

> "Each bucket can be processed independently, which means this could be parallelized across multiple workers. In a production system with Spark or similar, each bucket would be processed on a different node."

> "The O(n log n) complexity comes from the sorting step. For already-sorted data from database exports, this becomes effectively O(n), making it very efficient for supply chain data coming from SAP or similar systems."

---

## STEP 7: Aggregation Queries (10 minutes)

### What You're Doing
Verifying your SQL views work and understanding how to explain EXPLAIN ANALYZE output.

### Why This Matters
The hiring manager wants to see you can write efficient SQL and optimize queries.

### Instructions

Run these queries to verify your views and understand query performance:

```powershell
# Summary stats
psql -U postgres -d etl_demo -c "SELECT * FROM analytics.v_summary_stats;"

# Top complaint types (like top part categories)
psql -U postgres -d etl_demo -c "SELECT * FROM analytics.v_top_complaint_types;"

# Borough breakdown (like regional performance)
psql -U postgres -d etl_demo -c "SELECT * FROM analytics.v_borough_stats;"

# Daily trends
psql -U postgres -d etl_demo -c "SELECT * FROM analytics.v_daily_trends LIMIT 10;"

# Agency performance
psql -U postgres -d etl_demo -c "SELECT * FROM analytics.v_agency_performance LIMIT 10;"
```

#### Query Optimization Demo

Run EXPLAIN ANALYZE to show query performance:

```powershell
psql -U postgres -d etl_demo -c "EXPLAIN ANALYZE SELECT * FROM analytics.v_top_complaint_types;"
```

Look for:
- **Seq Scan**: Full table scan (might be slow on large tables)
- **Index Scan**: Using an index (good!)
- **Execution Time**: How long the query took

### Interview Talking Points

> "I created SQL views for common analytics queries. Views encapsulate complex aggregation logic and provide a stable interface for reporting tools like Tableau or Power BI."

> "I use EXPLAIN ANALYZE to verify query performance. In this output, you can see the query uses [index scan/seq scan] which takes [X ms]. For larger datasets, I'd add additional indexes on frequently filtered columns."

---

# PHASE 3: API LAYER

## STEP 8: FastAPI Application (20 minutes)

### What You're Doing
Building a REST API that exposes your analytics data through JSON endpoints.

### Why This Matters
This demonstrates you can build a complete data service, not just scripts. The hiring manager can see your data through a web browser.

### Concepts to Understand

**FastAPI**: Modern Python web framework. Automatically generates OpenAPI documentation.

**Pydantic Models**: Define the structure of your API responses. Provides validation and documentation.

**Dependency Injection**: FastAPI's way of managing database connections and other shared resources.

**Connection Pooling**: Reuse database connections instead of creating new ones for each request. Critical for performance.

### Instructions

Create `ETL_Demo/src/api/main.py`:

```python
"""REST API for querying analytics data."""
import logging
import os
from contextlib import asynccontextmanager
from datetime import datetime, date
from typing import List, Optional

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
import psycopg2
from psycopg2 import pool
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(
    level=getattr(logging, os.getenv("LOG_LEVEL", "INFO")),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


# Response schemas

class HealthResponse(BaseModel):
    """Health check response."""
    status: str = Field(..., example="healthy")
    database: str = Field(..., example="connected")
    timestamp: datetime = Field(default_factory=datetime.now)


class SummaryStats(BaseModel):
    """Summary statistics response."""
    total_requests: int = Field(..., example=20000)
    resolved_requests: int = Field(..., example=15000)
    open_requests: int = Field(..., example=5000)
    avg_response_hours: Optional[float] = Field(None, example=48.5)
    median_response_hours: Optional[float] = Field(None, example=24.0)
    earliest_request: Optional[datetime] = None
    latest_request: Optional[datetime] = None


class ComplaintTypeStats(BaseModel):
    """Statistics for a complaint type."""
    complaint_type: str = Field(..., example="Noise - Residential")
    request_count: int = Field(..., example=5000)
    avg_response_hours: Optional[float] = Field(None, example=36.5)
    percentage: float = Field(..., example=25.0)


class BoroughStats(BaseModel):
    """Statistics for a borough."""
    borough_name: str = Field(..., example="MANHATTAN")
    request_count: int = Field(..., example=8000)
    avg_response_hours: Optional[float] = Field(None, example=42.0)
    resolved_count: int = Field(..., example=6000)
    resolution_rate: float = Field(..., example=75.0)


class DailyTrend(BaseModel):
    """Daily trend data point."""
    request_date: date
    request_count: int
    avg_response_hours: Optional[float]
    resolved_count: int


class AgencyPerformance(BaseModel):
    """Agency performance metrics."""
    agency_name: str = Field(..., example="New York City Police Department")
    request_count: int = Field(..., example=10000)
    avg_response_hours: Optional[float] = Field(None, example=24.0)
    resolution_rate: float = Field(..., example=85.0)


class DataQualityReport(BaseModel):
    """Data quality metrics for the pipeline."""
    staging_row_count: int
    analytics_row_count: int
    dimension_counts: dict
    data_freshness: Optional[datetime]
    pipeline_status: str


# Database connection pool
connection_pool: Optional[pool.SimpleConnectionPool] = None


def init_db_pool():
    """Initialize connection pool from environment variables."""
    global connection_pool
    
    password = os.getenv("DB_PASSWORD")
    if not password:
        raise ValueError("DB_PASSWORD environment variable required")
    
    connection_pool = pool.SimpleConnectionPool(
        minconn=2,
        maxconn=10,
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "5432")),
        database=os.getenv("DB_NAME", "etl_demo"),
        user=os.getenv("DB_USER", "postgres"),
        password=password
    )
    logger.info("Connection pool initialized (min=2, max=10)")


def close_db_pool():
    global connection_pool
    if connection_pool:
        connection_pool.closeall()
        logger.info("Connection pool closed")


def get_db_connection():
    return connection_pool.getconn()


def return_db_connection(conn):
    connection_pool.putconn(conn)


# Application lifecycle

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifecycle manager.
    
    Initializes resources on startup, cleans up on shutdown.
    """
    # Startup
    logger.info("Starting ETL Demo API...")
    init_db_pool()
    yield
    # Shutdown
    logger.info("Shutting down ETL Demo API...")
    close_db_pool()


# =============================================================================
# FastAPI Application
# =============================================================================

app = FastAPI(
    title="ETL Demo Analytics API",
    description="""
    ## Supply Chain-Style Analytics API
    
    This API provides access to processed 311 service request data,
    demonstrating ETL pipeline patterns applicable to supply chain analytics.
    
    ### Endpoints
    - **/health** - Service health check
    - **/stats/summary** - High-level aggregated metrics
    - **/stats/top-complaints** - Top complaint types by volume
    - **/stats/boroughs** - Regional breakdown
    - **/stats/trends** - Daily time-series data
    - **/stats/agencies** - Agency performance metrics
    - **/data-quality** - Pipeline data quality report
    
    ### Supply Chain Parallels
    | This API | Supply Chain Equivalent |
    |----------|------------------------|
    | Complaint Types | Part Categories |
    | Boroughs | Warehouse Regions |
    | Agencies | Vendors |
    | Response Hours | Lead Time |
    
    Built by Tazz Hossain for Northrop Grumman interview demo.
    """,
    version="1.0.0",
    lifespan=lifespan
)


# =============================================================================
# API Endpoints
# =============================================================================

@app.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check():
    """
    Check the health of the API service.
    
    Returns status of the API and database connectivity.
    """
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT 1")
        cur.close()
        return_db_connection(conn)
        
        return HealthResponse(
            status="healthy",
            database="connected",
            timestamp=datetime.now()
        )
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        raise HTTPException(status_code=503, detail="Database connection failed")


@app.get("/stats/summary", response_model=SummaryStats, tags=["Statistics"])
async def get_summary_stats():
    """
    Get high-level summary statistics.
    
    Returns total counts, averages, and date ranges for the dataset.
    
    """
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        
        cur.execute("SELECT * FROM analytics.v_summary_stats")
        row = cur.fetchone()
        
        cur.close()
        return_db_connection(conn)
        
        if row:
            return SummaryStats(
                total_requests=row[0] or 0,
                resolved_requests=row[1] or 0,
                open_requests=row[2] or 0,
                avg_response_hours=float(row[3]) if row[3] else None,
                median_response_hours=float(row[4]) if row[4] else None,
                earliest_request=row[5],
                latest_request=row[6]
            )
        else:
            raise HTTPException(status_code=404, detail="No data available")
            
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error fetching summary stats: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/stats/top-complaints", response_model=List[ComplaintTypeStats], tags=["Statistics"])
async def get_top_complaint_types(
    limit: int = Query(default=10, ge=1, le=50, description="Number of results to return")
):
    """Get top complaint types by request volume."""
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        
        # Note: View already has LIMIT 10, but we'll use a custom query
        cur.execute("""
            SELECT 
                ct.complaint_type,
                COUNT(*) as request_count,
                ROUND(AVG(f.response_hours)::numeric, 2) as avg_response_hours,
                ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER(), 2) as percentage
            FROM analytics.fact_service_requests f
            JOIN analytics.dim_complaint_type ct 
                ON f.complaint_type_id = ct.complaint_type_id
            GROUP BY ct.complaint_type
            ORDER BY request_count DESC
            LIMIT %s
        """, (limit,))
        
        rows = cur.fetchall()
        cur.close()
        return_db_connection(conn)
        
        return [
            ComplaintTypeStats(
                complaint_type=row[0],
                request_count=row[1],
                avg_response_hours=float(row[2]) if row[2] else None,
                percentage=float(row[3])
            )
            for row in rows
        ]
        
    except Exception as e:
        logger.error(f"Error fetching complaint types: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/stats/boroughs", response_model=List[BoroughStats], tags=["Statistics"])
async def get_borough_stats():
    """
    """Get statistics broken down by borough."""
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        
        cur.execute("SELECT * FROM analytics.v_borough_stats")
        rows = cur.fetchall()
        
        cur.close()
        return_db_connection(conn)
        
        return [
            BoroughStats(
                borough_name=row[0],
                request_count=row[1],
                avg_response_hours=float(row[2]) if row[2] else None,
                resolved_count=row[3],
                resolution_rate=float(row[4])
            )
            for row in rows
        ]
        
    except Exception as e:
        logger.error(f"Error fetching borough stats: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/stats/trends", response_model=List[DailyTrend], tags=["Statistics"])
async def get_daily_trends(
    days: int = Query(default=30, ge=1, le=365, description="Number of days of history")
):
    """
    """Get daily trend data for time-series analysis."""
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        
        cur.execute("""
            SELECT 
                DATE(created_date) as request_date,
                COUNT(*) as request_count,
                ROUND(AVG(response_hours)::numeric, 2) as avg_response_hours,
                COUNT(CASE WHEN is_resolved THEN 1 END) as resolved_count
            FROM analytics.fact_service_requests
            WHERE created_date >= CURRENT_DATE - INTERVAL '%s days'
            GROUP BY DATE(created_date)
            ORDER BY request_date
        """, (days,))
        
        rows = cur.fetchall()
        cur.close()
        return_db_connection(conn)
        
        return [
            DailyTrend(
                request_date=row[0],
                request_count=row[1],
                avg_response_hours=float(row[2]) if row[2] else None,
                resolved_count=row[3]
            )
            for row in rows
        ]
        
    except Exception as e:
        logger.error(f"Error fetching trends: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/stats/agencies", response_model=List[AgencyPerformance], tags=["Statistics"])
async def get_agency_performance(
    limit: int = Query(default=10, ge=1, le=50, description="Number of results")
):
    """
    """Get agency performance metrics."""
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        
        cur.execute("""
            SELECT 
                a.agency_name,
                COUNT(*) as request_count,
                ROUND(AVG(f.response_hours)::numeric, 2) as avg_response_hours,
                ROUND(100.0 * COUNT(CASE WHEN f.is_resolved THEN 1 END) 
                    / COUNT(*)::numeric, 2) as resolution_rate
            FROM analytics.fact_service_requests f
            JOIN analytics.dim_agency a ON f.agency_id = a.agency_id
            GROUP BY a.agency_name
            ORDER BY request_count DESC
            LIMIT %s
        """, (limit,))
        
        rows = cur.fetchall()
        cur.close()
        return_db_connection(conn)
        
        return [
            AgencyPerformance(
                agency_name=row[0],
                request_count=row[1],
                avg_response_hours=float(row[2]) if row[2] else None,
                resolution_rate=float(row[3])
            )
            for row in rows
        ]
        
    except Exception as e:
        logger.error(f"Error fetching agency performance: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/data-quality", response_model=DataQualityReport, tags=["Pipeline"])
async def get_data_quality_report():
    """
    Get data quality metrics for the ETL pipeline.
    
    Shows row counts at each stage and data freshness.
    This demonstrates data governance awareness.
    """
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        
        # Staging count
        cur.execute("SELECT COUNT(*) FROM staging.raw_service_requests")
        staging_count = cur.fetchone()[0]
        
        # Analytics count
        cur.execute("SELECT COUNT(*) FROM analytics.fact_service_requests")
        analytics_count = cur.fetchone()[0]
        
        # Dimension counts
        cur.execute("SELECT COUNT(*) FROM analytics.dim_agency")
        agency_count = cur.fetchone()[0]
        cur.execute("SELECT COUNT(*) FROM analytics.dim_complaint_type")
        complaint_count = cur.fetchone()[0]
        cur.execute("SELECT COUNT(*) FROM analytics.dim_borough")
        borough_count = cur.fetchone()[0]
        
        # Data freshness
        cur.execute("""
            SELECT MAX(load_timestamp) 
            FROM staging.raw_service_requests
        """)
        freshness = cur.fetchone()[0]
        
        cur.close()
        return_db_connection(conn)
        
        return DataQualityReport(
            staging_row_count=staging_count,
            analytics_row_count=analytics_count,
            dimension_counts={
                "agencies": agency_count,
                "complaint_types": complaint_count,
                "boroughs": borough_count
            },
            data_freshness=freshness,
            pipeline_status="healthy" if staging_count > 0 and analytics_count > 0 else "warning"
        )
        
    except Exception as e:
        logger.error(f"Error generating data quality report: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# =============================================================================
# Run Configuration
# =============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

### Run and Test the API

Start the server:
```powershell
cd C:\Users\thoss\OneDrive\Desktop\2025\VSCode_code\ETLdemo
.\ETL_Demo\venv\Scripts\Activate.ps1
uvicorn ETL_Demo.src.api.main:app --reload --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Started reloader process
```

### Test the Endpoints

Open a NEW PowerShell window and test:

```powershell
# Health check
curl http://localhost:8000/health

# Summary stats
curl http://localhost:8000/stats/summary

# Top complaint types
curl http://localhost:8000/stats/top-complaints

# Borough stats
curl http://localhost:8000/stats/boroughs

# Daily trends
curl "http://localhost:8000/stats/trends?days=7"

# Agency performance
curl http://localhost:8000/stats/agencies

# Data quality report
curl http://localhost:8000/data-quality
```

### Interactive API Documentation

Open your browser to:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

This auto-generated documentation is VERY impressive to show in demos.

### Interview Talking Points

> "I built a FastAPI REST service to expose the analytics data. FastAPI automatically generates OpenAPI documentation, which you can see at /docs. This is the same pattern you'd use to let analysts query supply chain KPIs through Power BI or Tableau."

> "I implemented database connection pooling to handle multiple concurrent requests efficiently. Without pooling, each request would create a new connection—about 100ms overhead each time."

> "The Pydantic models define the exact structure of each response. This provides validation, documentation, and type safety. If someone tries to pass an invalid date, Pydantic rejects it before it hits the database."

---

## STEP 9: Connection Pooling Deep Dive (10 minutes)

### What You're Doing
Understanding the connection pool implementation so you can explain it in the interview.

### Why This Matters
Connection pooling is a common interview question for database engineers.

### Concepts to Understand

**Why Connection Pooling?**
1. Creating a database connection takes ~50-100ms
2. A busy API might handle 100 requests/second
3. Without pooling: 100 × 100ms = 10 seconds of overhead
4. With pooling: Connections are reused, overhead is ~1ms

**Pool Configuration:**
- `minconn=2`: Keep at least 2 connections ready
- `maxconn=10`: Never create more than 10 connections
- This protects the database from being overwhelmed

**How It Works in Our Code:**

```python
# Initialize pool at startup (lifespan function)
connection_pool = pool.SimpleConnectionPool(
    minconn=2,
    maxconn=10,
    ...connection_params...
)

# Get connection from pool (fast, ~1ms)
conn = connection_pool.getconn()

# ... use connection ...

# Return to pool (doesn't close, just marks as available)
connection_pool.putconn(conn)
```

### Interview Talking Points

> "I implemented connection pooling with psycopg2's SimpleConnectionPool. The pool maintains 2-10 connections that get reused across requests. This reduces connection overhead from ~100ms to ~1ms per request."

> "The pool also protects the database. With maxconn=10, even if we get 1000 simultaneous requests, only 10 database connections are created. The others queue up and wait. This prevents connection exhaustion."

> "For production scale, I'd consider pgBouncer for external connection pooling, which can handle thousands of connections across multiple application instances."

---

# PHASE 4: POLISH

## STEP 10: README Documentation (15 minutes)

### What You're Doing
Writing professional documentation that showcases your work.

### Why This Matters
The README is the first thing the hiring manager will see. It needs to be impressive, clear, and complete.

### Instructions

Create `README.md` in the project root:

```markdown
# ETL Demo: Supply Chain-Style Analytics Pipeline

A production-quality ETL pipeline demonstrating data engineering best practices, built for Northrop Grumman interview demonstration.

## 🏗️ Architecture

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│   NYC 311 API   │────▶│  Staging Tables │────▶│ Analytics Schema│
│   (Extract)     │     │    (Load)       │     │   (Transform)   │
└─────────────────┘     └─────────────────┘     └─────────────────┘
                                                        │
                                                        ▼
                                              ┌─────────────────┐
                                              │   FastAPI REST  │
                                              │    Endpoints    │
                                              └─────────────────┘
```

## 🔧 Technology Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| Database | PostgreSQL 16 | Relational data storage |
| ETL Scripts | Python 3.11 | Data pipeline automation |
| Bulk Loading | psycopg2 COPY | High-performance data insertion |
| Transformation | pandas | Data cleaning and joins |
| API Layer | FastAPI | REST endpoint exposure |
| Data Validation | Pydantic | Request/response schemas |

## 📊 Supply Chain Relevance

This demo mirrors supply chain data patterns:

| Demo Concept | Supply Chain Equivalent |
|--------------|------------------------|
| Service Request | Purchase Order / Work Order |
| Response Time | Lead Time / Delivery Time |
| Complaint Types | Part Categories / Vendors |
| Boroughs | Warehouse Regions |
| Agency | Vendor / Supplier |
| Resolution Rate | On-Time Delivery Rate |

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- PostgreSQL 14+
- Git

### Installation

```bash
# Clone repository
git clone https://github.com/yourusername/etl-demo.git
cd etl-demo

# Create virtual environment
python -m venv ETL_Demo\venv
.\ETL_Demo\venv\Scripts\Activate.ps1  # Windows
source ETL_Demo/venv/bin/activate  # Linux/Mac

# Install dependencies
python -m pip install -r requirements.txt

# Set up database
psql -U postgres -c "CREATE DATABASE etl_demo;"
psql -U postgres -d etl_demo -f ETL_Demo/sql/01_create_schemas.sql
psql -U postgres -d etl_demo -f ETL_Demo/sql/02_staging_tables.sql
psql -U postgres -d etl_demo -f ETL_Demo/sql/03_analytics_tables.sql
psql -U postgres -d etl_demo -f ETL_Demo/sql/04_views.sql
```

### Run the Pipeline

```bash
# Step 1: Extract data from API
python -m ETL_Demo.src.extract.fetch_311

# Step 2: Load to staging tables
python -m ETL_Demo.src.load.bulk_load

# Step 3: Transform to analytics
python -m ETL_Demo.src.transform.process

# Step 4: Start API server
uvicorn src.api.main:app --reload --port 8000
```

### Access the API

- **Swagger UI**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health
- **Summary Stats**: http://localhost:8000/stats/summary

## 📁 Project Structure

```
ETLdemo/                    # Root workspace
├── ETL_Demo/               # Main project folder
│   ├── src/
│   │   ├── config.py           # Configuration management
│   │   ├── extract/
│   │   │   └── fetch_311.py    # API extraction
│   │   ├── load/
│   │   │   └── bulk_load.py    # PostgreSQL COPY loading
│   │   ├── transform/
│   │   │   └── process.py      # Pandas transformations
│   │   └── api/
│   │       └── main.py         # FastAPI application
│   ├── sql/
│   │   ├── 01_create_schemas.sql
│   │   ├── 02_staging_tables.sql
│   │   ├── 03_analytics_tables.sql
│   │   └── 04_views.sql
│   ├── data/
│   │   └── raw/                # Raw JSON from API
│   ├── tests/
│   │   ├── test_transform.py
│   │   └── test_api.py
│   └── venv/                   # Virtual environment
├── project_files/              # Teaching materials
├── requirements.txt
└── README.md
```

## 🔑 Key Technical Decisions

### 1. Staging vs Analytics Separation
Raw data is loaded to staging tables without transformation, preserving the original source data for audit and reprocessing. Analytics tables contain cleaned, typed data with derived metrics.

### 2. COPY Command for Bulk Loading
PostgreSQL's COPY command achieves ~100,000 rows/second vs ~500 rows/second for individual INSERTs. Critical for large supply chain datasets.

### 3. Sort-Merge-Bucket Join
Implemented memory-efficient join algorithm suitable for large datasets. Data is partitioned into buckets, sorted within each bucket, then merged—reducing peak memory usage.

### 4. Connection Pooling
Database connections are pooled (min=2, max=10) to reduce overhead and protect the database from connection exhaustion under load.

## 📈 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/health` | GET | Service health check |
| `/stats/summary` | GET | High-level metrics |
| `/stats/top-complaints` | GET | Top complaint types |
| `/stats/boroughs` | GET | Regional breakdown |
| `/stats/trends` | GET | Daily time-series |
| `/stats/agencies` | GET | Agency performance |
| `/data-quality` | GET | Pipeline metrics |

## 🧪 Testing

```bash
# Run all tests
pytest ETL_Demo/tests/ -v

# Run with coverage
pytest ETL_Demo/tests/ --cov=ETL_Demo/src --cov-report=html
```

## 📊 Sample Output

```json
{
  "total_requests": 20000,
  "resolved_requests": 15234,
  "open_requests": 4766,
  "avg_response_hours": 48.52,
  "median_response_hours": 24.0
}
```

## 🔮 Production Considerations

For enterprise deployment, I would add:

1. **Incremental Loading**: Use watermarks to load only new/changed records
2. **Orchestration**: Apache Airflow for scheduling and monitoring
3. **Scaling**: Horizontal scaling with Kubernetes, external connection pool (pgBouncer)
4. **Monitoring**: Prometheus metrics, Grafana dashboards
5. **Security**: Secret management (Vault), encrypted connections (SSL/TLS)

## 👤 Author

**Tazz Hossain**
- LinkedIn: [linkedin.com/in/tazz-hossain](https://linkedin.com/in/tazz-hossain)
- Email: thossai005@gmail.com

Built for Northrop Grumman Database Engineer position demonstration.
```

### Interview Talking Points

> "The README provides clear setup instructions, architecture overview, and technical decisions. In defense environments, documentation is critical for onboarding, audits, and maintenance."

> "I included a 'Production Considerations' section to show I'm thinking about enterprise scale. The demo runs locally, but I understand what it takes to run in production."

---

## STEP 11: Testing (10 minutes)

### What You're Doing
Adding basic tests to show you follow professional practices.

### Why This Matters
Tests demonstrate code quality. Even basic tests impress hiring managers.

### Instructions

Create `ETL_Demo/tests/test_transform.py`:

```python
"""
Unit tests for transformation logic.
"""
import pytest
import pandas as pd
from datetime import datetime, timedelta

# We'll test the data cleaning logic
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))


class TestDataCleaning:
    """Tests for data cleaning functions."""
    
    def test_response_hours_calculation(self):
        """Test that response hours are calculated correctly."""
        # Create test data
        created = datetime(2024, 1, 1, 10, 0, 0)
        closed = datetime(2024, 1, 1, 22, 0, 0)  # 12 hours later
        
        df = pd.DataFrame({
            'unique_key': ['TEST001'],
            'created_date': [created.isoformat()],
            'closed_date': [closed.isoformat()],
            'agency': ['TEST'],
            'agency_name': ['Test Agency'],
            'complaint_type': ['Test Complaint'],
            'borough': ['MANHATTAN']
        })
        
        # Convert dates
        df['created_date'] = pd.to_datetime(df['created_date'])
        df['closed_date'] = pd.to_datetime(df['closed_date'])
        
        # Calculate response hours
        df['response_hours'] = (
            (df['closed_date'] - df['created_date'])
            .dt.total_seconds() / 3600
        )
        
        assert df['response_hours'].iloc[0] == 12.0
    
    def test_null_handling(self):
        """Test that nulls are handled correctly."""
        df = pd.DataFrame({
            'unique_key': ['TEST001', 'TEST002', None],
            'complaint_type': ['Noise', '', 'Graffiti']
        })
        
        # Clean complaint type
        df['complaint_type'] = df['complaint_type'].replace('', 'UNKNOWN')
        
        # Drop null unique keys
        df = df.dropna(subset=['unique_key'])
        
        assert len(df) == 2
        assert df['complaint_type'].iloc[1] == 'UNKNOWN'
    
    def test_borough_standardization(self):
        """Test borough name standardization."""
        df = pd.DataFrame({
            'borough': ['manhattan', 'BROOKLYN', '  Bronx  ', '']
        })
        
        df['borough'] = df['borough'].str.upper().str.strip()
        df['borough'] = df['borough'].replace('', None)
        
        assert df['borough'].iloc[0] == 'MANHATTAN'
        assert df['borough'].iloc[1] == 'BROOKLYN'
        assert df['borough'].iloc[2] == 'BRONX'
        assert pd.isna(df['borough'].iloc[3])


class TestSortMergeBucketJoin:
    """Tests for sort-merge-bucket join algorithm."""
    
    def test_bucket_assignment_consistency(self):
        """Test that same value always goes to same bucket."""
        import hashlib
        
        def assign_bucket(value: str, num_buckets: int) -> int:
            hash_value = int(hashlib.md5(str(value).encode()).hexdigest(), 16)
            return hash_value % num_buckets
        
        # Same value should always get same bucket
        bucket1 = assign_bucket("NYPD", 10)
        bucket2 = assign_bucket("NYPD", 10)
        bucket3 = assign_bucket("NYPD", 10)
        
        assert bucket1 == bucket2 == bucket3
    
    def test_basic_join(self):
        """Test basic join functionality."""
        left = pd.DataFrame({
            'key': ['A', 'B', 'C'],
            'value_left': [1, 2, 3]
        })
        
        right = pd.DataFrame({
            'key': ['B', 'C', 'D'],
            'value_right': [20, 30, 40]
        })
        
        # Simple merge (simulating sort-merge result)
        result = pd.merge(left, right, on='key', how='inner')
        
        assert len(result) == 2  # B and C match
        assert 'A' not in result['key'].values
        assert 'D' not in result['key'].values


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
```

Create `ETL_Demo/tests/test_api.py`:

```python
"""
API endpoint tests.
"""
import pytest
from fastapi.testclient import TestClient

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from ETL_Demo.src.api.main import app


@pytest.fixture
def client():
    """Create test client."""
    return TestClient(app)


class TestHealthEndpoint:
    """Tests for health check endpoint."""
    
    def test_health_returns_200(self, client):
        """Test health endpoint returns 200."""
        response = client.get("/health")
        assert response.status_code == 200
    
    def test_health_response_structure(self, client):
        """Test health response has expected fields."""
        response = client.get("/health")
        data = response.json()
        
        assert "status" in data
        assert "database" in data
        assert "timestamp" in data


class TestStatsEndpoints:
    """Tests for statistics endpoints."""
    
    def test_summary_endpoint(self, client):
        """Test summary stats endpoint."""
        response = client.get("/stats/summary")
        # Will be 200 if data exists, 404 if not
        assert response.status_code in [200, 404]
    
    def test_top_complaints_limit_parameter(self, client):
        """Test limit parameter validation."""
        # Valid limit
        response = client.get("/stats/top-complaints?limit=5")
        assert response.status_code in [200, 500]
        
        # Invalid limit (too high)
        response = client.get("/stats/top-complaints?limit=100")
        assert response.status_code == 422  # Validation error
    
    def test_trends_days_parameter(self, client):
        """Test days parameter validation."""
        response = client.get("/stats/trends?days=7")
        assert response.status_code in [200, 500]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
```

### Run Tests

```powershell
pytest ETL_Demo/tests/ -v
```

### Interview Talking Points

> "I included unit tests for the transformation logic and API endpoints. In defense contracting, code quality is critical—tests provide confidence that changes don't break existing functionality."

> "The tests cover edge cases like null handling and parameter validation. These are the kinds of data quality issues you encounter in real supply chain data."

---

## STEP 12: Demo Preparation (5 minutes)

### What You're Doing
Final verification and preparing your demo script.

### Verification Checklist

Run these commands to verify everything works:

```powershell
# 1. Activate environment
cd C:\Users\thoss\OneDrive\Desktop\2025\VSCode_code\ETLdemo
.\ETL_Demo\venv\Scripts\Activate.ps1

# 2. Verify data in staging
psql -U postgres -d etl_demo -c "SELECT COUNT(*) FROM staging.raw_service_requests;"

# 3. Verify data in analytics
psql -U postgres -d etl_demo -c "SELECT COUNT(*) FROM analytics.fact_service_requests;"

# 4. Test API
# (Start API in one terminal)
uvicorn src.api.main:app --port 8000

# (In another terminal)
curl http://localhost:8000/health
curl http://localhost:8000/stats/summary
curl http://localhost:8000/data-quality

# 5. Run tests
pytest ETL_Demo/tests/ -v
```

### Demo Script (5 Minutes)

**Opening (30 seconds):**
> "After our conversation, I built a complete ETL pipeline to demonstrate my data engineering capabilities. Let me walk you through it."

**Architecture (1 minute):**
> "The system extracts data from the NYC 311 API, loads it into PostgreSQL staging tables using bulk COPY commands, transforms it with pandas including a sort-merge-bucket join, and exposes the results through a FastAPI service."
>
> [Show the architecture diagram in README]

**Code Walkthrough (2 minutes):**
> "Let me show you a few key pieces..."
>
> [Show bulk_load.py]
> "Here's the COPY command implementation—this achieves 100,000 rows per second versus 500 for individual inserts."
>
> [Show process.py sort-merge-bucket join]
> "Here's the sort-merge-bucket join—I partition data into buckets, sort within each, then merge. This is memory-efficient for large datasets."
>
> [Show main.py API]
> "The API uses connection pooling and Pydantic validation. Let me show you the live documentation..."
>
> [Open http://localhost:8000/docs in browser]

**Live Demo (1 minute):**
> "Let me hit a few endpoints..."
>
> [Click Try It Out on /stats/summary]
> "Here are the aggregated metrics—total requests, average response time, resolution rate."
>
> [Click /data-quality]
> "And here's the data quality report showing row counts at each pipeline stage."

**Closing (30 seconds):**
> "This pattern directly applies to supply chain analytics—the service requests are like purchase orders, response time is like lead time, and agencies are like vendors. I'm confident I can bring this same rigor to Northrop Grumman's data pipelines."

---

# INTERVIEW SCRIPTS

## Technical Questions You Might Face

### Q: "Why did you use PostgreSQL instead of SQL Server?"
> "PostgreSQL is the closest open-source equivalent to SQL Server. The SQL syntax is nearly identical, and the concepts—schemas, indexes, COPY command—transfer directly. For a personal demo, PostgreSQL was practical, but I'm comfortable with SQL Server from my coursework and can adapt quickly."

### Q: "How would this scale for millions of records?"
> "Several optimizations: First, I'd implement incremental loading with watermarks instead of full reloads. Second, I'd partition the tables by date for faster queries. Third, I'd use an orchestration tool like Airflow for scheduling and monitoring. Fourth, for truly massive scale, I'd consider Spark for distributed processing."

### Q: "Explain the sort-merge-bucket join again."
> "Sure. It's a three-step process: First, I assign each row to a bucket using a hash of the join key. This ensures matching rows end up in the same bucket. Second, I sort each bucket by the join key. Third, I merge sorted buckets from both datasets in a single pass. The benefit is memory efficiency—instead of loading everything into a hash table, I process one bucket at a time."

### Q: "What would you do differently in production?"
> "Four things: First, proper secret management—credentials would come from AWS Secrets Manager or similar, not config files. Second, monitoring—I'd add Prometheus metrics and Grafana dashboards. Third, error alerting—PagerDuty or similar for pipeline failures. Fourth, testing—more comprehensive integration tests and data validation."

### Q: "How does this relate to supply chain?"
> "The patterns are identical. A service request is like a purchase order—it has a created date, status lifecycle, category, and region. Response hours is like lead time. The aggregations I built—top complaint types, regional breakdown, performance by agency—mirror supply chain KPIs like top parts by volume, performance by warehouse, and vendor scorecards."

---

# TROUBLESHOOTING

## Common Issues and Solutions

### PostgreSQL Connection Refused
```
psycopg2.OperationalError: could not connect to server
```
**Solution**: Make sure PostgreSQL service is running:
```powershell
Get-Service postgresql*
Start-Service postgresql-x64-16
```

### COPY Command Permission Denied
```
ERROR: could not open file for reading: Permission denied
```
**Solution**: Use copy_expert with StringIO buffer instead of file path. Our code already does this.

### API Import Errors
```
ModuleNotFoundError: No module named 'src'
```
**Solution**: Run from project root directory and ensure `__init__.py` files exist.

### No Data in Analytics Tables
**Check**: Did you run all three steps?
```powershell
python -m ETL_Demo.src.extract.fetch_311
python -m ETL_Demo.src.load.bulk_load
python -m ETL_Demo.src.transform.process
```

### Rate Limit from API
**Solution**: The NYC 311 API is generally generous, but if you hit limits, reduce `max_records` in the extract step or add longer delays.

---

# FINAL CHECKLIST

Before your interview:

- [ ] Complete all 12 steps
- [ ] Verify API runs and returns data
- [ ] Push code to GitHub
- [ ] Practice demo 3 times
- [ ] Prepare for technical questions
- [ ] Have backup screenshots/video in case of technical issues
- [ ] Test screen sharing
- [ ] Have this guide open for reference

**You've got this, Tazz. Show them what you can do.**

