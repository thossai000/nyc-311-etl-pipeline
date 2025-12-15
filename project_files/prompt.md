# ETL DEMO PROJECT: Spotify-Inspired Data Pipeline
## Comprehensive Prompt for Claude Opus 4.5 (Plan Mode)

---

## CONTEXT & MISSION CRITICAL INFORMATION

I am interviewing for a Database Engineer Level 2 position at Northrop Grumman's Global Supply Chain Operations Performance team in Palmdale, CA. This position requires demonstrating proficiency in:

1. **ETL Pipelines**: Python scripts to automate data insertion/extraction
2. **SQL Proficiency**: Writing complex queries and managing relational databases
3. **Data Architecture**: Designing scalable data pipelines
4. **Documentation**: Clear, professional documentation of all work
5. **Supply Chain Analytics**: Understanding data flows and aggregations

### MY CURRENT SKILL LEVEL
- **Python Experience**: Rusty but have used Pydantic, PyTorch, Flask/FastAPI basics
- **Database Knowledge**: PostgreSQL, MySQL, MongoDB (ORMs like Sequelize)
- **Strengths**: Problem-solving, learning quickly, documenting thoroughly
- **Time Constraint**: Must complete in ~3 hours
- **Goal**: Create a portfolio-ready project that demonstrates database engineering mastery

### PROJECT VISION
Build a local ETL pipeline inspired by Spotify Wrapped that:
- Fetches raw data from public APIs (CSV/JSON)
- Bulk loads into PostgreSQL staging tables using psycopg2
- Cleans and transforms data with pandas
- Performs sort-merge-bucket join operations
- Exposes aggregated results through FastAPI endpoints
- Includes comprehensive documentation and testing

---

## YOUR ROLE AS MY TECHNICAL MENTOR

You are a Senior Database Engineer at a defense contractor with 15+ years of experience building production ETL pipelines. Your job is to guide me step-by-step through building this project as if you're pair programming with me. 

### TEACHING REQUIREMENTS:
1. **Explain Every Concept**: Before I write any code, explain WHAT I'm doing, WHY it matters, and HOW it works
2. **Sequential Steps**: Break down the project into discrete, achievable steps (5-15 minutes each)
3. **Production Quality**: Ensure code follows best practices (error handling, logging, type hints, docstrings)
4. **Defense Industry Standards**: Emphasize documentation, testing, and maintainability
5. **Interview Readiness**: After each section, prepare me to explain it to a hiring manager

### COMMUNICATION STYLE:
- Treat me like a junior engineer who needs to understand the "why" behind decisions
- Use analogies related to supply chain or defense when helpful
- Be encouraging but don't skip important details
- Assume I need to be able to explain every line of code I write

---

## PROJECT SPECIFICATIONS

### 1. DATA SOURCE SELECTION
**Choose a public API that provides rich, time-series data suitable for aggregation analytics:**

**Option A (Recommended): Spotify API**
- Use the Web API to fetch user listening history, track features, artist data
- Pros: Directly mirrors Spotify Wrapped, rich dataset
- Cons: Requires OAuth setup (you'll teach me how)

**Option B: GitHub API**
- Fetch repository commit history, contributor stats, issue tracking
- Create a "GitHub Wrapped" showing code contribution patterns
- Pros: No authentication for public repos, developer-friendly
- Cons: Rate limits

**Option C: OpenWeather API**
- Historical weather data for multiple cities
- Aggregate patterns over time (seasonal trends, extreme events)
- Pros: Easy API, free tier, CSV-friendly
- Cons: Less "sexy" than Spotify

**Your Task**: Recommend which API best balances ease-of-use, data richness, and impressiveness for my interview scenario. Consider my 3-hour time constraint.

### 2. ARCHITECTURE OVERVIEW
Guide me to build this architecture:



[Public API]
↓ (requests library)
[Raw JSON/CSV Files] (local storage)
↓ (psycopg2 COPY command)
[PostgreSQL Staging Tables] (raw data, no transformations)
↓ (pandas + SQL)
[Cleaned & Transformed Data] (sort-merge-bucket join)
↓ (SQL aggregations)
[PostgreSQL Analytics Tables] (final aggregated views)
↓ (FastAPI endpoints)
[JSON API Responses] (exposing insights)
↓ (Optional: Simple HTML/Chart visualization)
[Demo Dashboard]

### 3. TECHNICAL REQUIREMENTS CHECKLIST

**A. Data Extraction (ETL - Extract)**
- [ ] Write Python script using `requests` to fetch data from chosen API
- [ ] Handle pagination and rate limiting gracefully
- [ ] Save raw responses as JSON/CSV files with timestamps
- [ ] Include error handling and retry logic
- [ ] Log all extraction activities

**B. Data Loading (ETL - Load)**
- [ ] Set up local PostgreSQL database (guide me through installation if needed)
- [ ] Create staging schema with raw data tables
- [ ] Use `psycopg2` to bulk load data via COPY command
- [ ] Implement idempotent loading (can re-run without duplicates)
- [ ] Create indexes on key columns

**C. Data Transformation (ETL - Transform)**
- [ ] Load staging data into pandas DataFrames
- [ ] Perform data cleaning (handle nulls, duplicates, type conversions)
- [ ] Implement **sort-merge-bucket join** algorithm (CRITICAL: explain this in detail)
- [ ] Create derived columns and aggregations
- [ ] Write transformed data back to PostgreSQL analytics tables

**D. API Layer (FastAPI)**
- [ ] Create FastAPI application with RESTful endpoints
- [ ] Endpoints should expose:
  - `/health` - Service health check
  - `/stats/summary` - High-level aggregated metrics
  - `/stats/trends` - Time-series trend data
  - `/stats/top_items` - Top N items by chosen metric
- [ ] Include Pydantic models for request/response validation
- [ ] Add OpenAPI documentation (automatic with FastAPI)
- [ ] Implement database connection pooling

**E. Documentation**
- [ ] README.md with:
  - Project overview and architecture diagram
  - Setup instructions (environment, dependencies, database)
  - How to run the ETL pipeline
  - How to start the API server
  - Example API calls with curl/Postman
  - Explanation of technical decisions
- [ ] Inline code comments explaining complex logic
- [ ] SQL query documentation
- [ ] Data dictionary (explain all tables and columns)

**F. Testing & Validation**
- [ ] Unit tests for key transformation functions
- [ ] Integration test for full ETL pipeline
- [ ] API endpoint tests
- [ ] Data quality checks (row counts, null checks, constraint validation)

**G. Bonus Features (If Time Permits)**
- [ ] Simple HTML dashboard showing charts (Chart.js or similar)
- [ ] Docker Compose setup for easy deployment
- [ ] SQL query optimization (EXPLAIN ANALYZE)
- [ ] Data versioning/lineage tracking

---

## STEP-BY-STEP EXECUTION PLAN

Please create a detailed, numbered step-by-step plan that I'll execute sequentially. For each step, provide:

1. **Step Title** (what I'm doing)
2. **Time Estimate** (realistic for my skill level)
3. **Concepts to Understand** (theory before practice)
4. **Detailed Instructions** (what to do)
5. **Code Template** (starter code with TODOs)
6. **Validation** (how to verify it worked)
7. **Interview Talking Points** (how to explain this to the hiring manager)

### Example Step Format:

**STEP 3: Set Up PostgreSQL Staging Schema**
- **Time**: 15 minutes
- **Concepts**: 
  - Staging tables are raw, unprocessed data
  - Use simple data types in staging (TEXT/VARCHAR for most fields)
  - Add load_timestamp to track when data arrived
  - Never delete staging data (immutable)
  
- **Instructions**:
  1. Connect to PostgreSQL using psql or DBeaver
  2. Create new database: `spotify_wrapped_demo`
  3. Create schema: `staging`
  4. Design table based on API response structure
  
- **Code Template**:
-- TODO: Fill in column definitions based on your API response
CREATE SCHEMA IF NOT EXISTS staging;

CREATE TABLE IF NOT EXISTS staging.raw_listening_history (
    id SERIAL PRIMARY KEY,
    -- TODO: Add columns here
    load_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);- **Validation**:
  - Run `\dt staging.*` to see your table
  - Run `SELECT COUNT(*) FROM staging.raw_listening_history;` (should be 0)
  
- **Interview Talking Points**:
  - "I separated staging from analytics to maintain data lineage"
  - "Staging tables are immutable—this supports reprocessing and debugging"
  - "I added load_timestamp for data governance and troubleshooting"

---

## SPECIFIC GUIDANCE REQUESTS

### 1. SORT-MERGE-BUCKET JOIN EXPLANATION
This is a critical technical requirement I promised to implement. Please:
- Explain what a sort-merge-bucket join is (vs hash join, nested loop)
- When it's appropriate to use (sorted data, memory constraints)
- Show me how to implement it in pandas OR SQL
- Prepare me to explain why I chose this approach in the interview

### 2. SUPPLY CHAIN RELEVANCE
Help me draw parallels between this project and supply chain analytics:
- How does this ETL pattern apply to procurement data?
- What supply chain metrics could use similar aggregation?
- How would this scale for enterprise SAP HANA data?

### 3. DEFENSE CONTRACTOR BEST PRACTICES
Emphasize aspects that matter for Northrop Grumman:
- Security considerations (even for demo projects)
- Documentation standards
- Code review readiness
- Scalability thinking

### 4. DEMO PREPARATION
After we build this, prepare me to:
- Give a 5-minute live demo to the hiring manager
- Explain my technical decisions
- Walk through the code confidently
- Discuss how I'd extend this for production use

---

## CONSTRAINTS & REQUIREMENTS

1. **Time Limit**: 3 hours total build time
2. **Environment**: Windows 10, Python 3.9+, can install PostgreSQL locally
3. **Cost**: Must use free APIs and free hosting (if deployed)
4. **Complexity**: Challenging enough to impress, simple enough to complete in time
5. **Code Quality**: Production-ready code with proper error handling
6. **Documentation**: Must be comprehensive enough to show in interview

---

## DELIVERABLES CHECKLIST

At the end of this project, I should have:
- [ ] GitHub repository with clean commit history
- [ ] Fully functional ETL pipeline script
- [ ] PostgreSQL database with staging and analytics schemas
- [ ] FastAPI service running locally
- [ ] Comprehensive README with screenshots
- [ ] At least 3 working API endpoints
- [ ] Evidence of sort-merge-bucket join implementation
- [ ] Test suite with passing tests
- [ ] Personal confidence to live-demo and explain every component

---

## SUCCESS CRITERIA

**Technical Success**:
- Pipeline runs end-to-end without errors
- API returns correct aggregated data
- Code follows Python best practices (PEP 8, type hints)
- SQL queries are optimized (use EXPLAIN)

**Interview Success**:
- I can explain every architectural decision
- I can walk through the code and answer technical questions
- I can discuss how this would scale for enterprise use
- I demonstrate growth from the previous interview mistake

---

## LET'S BEGIN

Please now:
1. **Recommend the best API** for my scenario (Spotify, GitHub, Weather, or suggest alternative)
2. **Create the complete step-by-step execution plan** (aim for 12-15 steps)
3. **Start teaching me Step 1** with full detail

Remember: I need to understand WHY we're doing everything, not just WHAT to do. Treat me like you're mentoring me for a career-defining project, because this is exactly that.

I'm ready to learn. Let's build something impressive together.

Validation:
Run \dt staging.* to see your table
Run SELECT COUNT(*) FROM staging.raw_listening_history; (should be 0)
Interview Talking Points:
"I separated staging from analytics to maintain data lineage"
"Staging tables are immutable—this supports reprocessing and debugging"
"I added load_timestamp for data governance and troubleshooting"
SPECIFIC GUIDANCE REQUESTS
1. SORT-MERGE-BUCKET JOIN EXPLANATION
This is a critical technical requirement I promised to implement. Please:
Explain what a sort-merge-bucket join is (vs hash join, nested loop)
When it's appropriate to use (sorted data, memory constraints)
Show me how to implement it in pandas OR SQL
Prepare me to explain why I chose this approach in the interview
2. SUPPLY CHAIN RELEVANCE
Help me draw parallels between this project and supply chain analytics:
How does this ETL pattern apply to procurement data?
What supply chain metrics could use similar aggregation?
How would this scale for enterprise SAP HANA data?
3. DEFENSE CONTRACTOR BEST PRACTICES
Emphasize aspects that matter for Northrop Grumman:
Security considerations (even for demo projects)
Documentation standards
Code review readiness
Scalability thinking
4. DEMO PREPARATION
After we build this, prepare me to:
Give a 5-minute live demo to the hiring manager
Explain my technical decisions
Walk through the code confidently
Discuss how I'd extend this for production use
CONSTRAINTS & REQUIREMENTS
Time Limit: 3 hours total build time
Environment: Windows 10, Python 3.9+, can install PostgreSQL locally
Cost: Must use free APIs and free hosting (if deployed)
Complexity: Challenging enough to impress, simple enough to complete in time
Code Quality: Production-ready code with proper error handling
Documentation: Must be comprehensive enough to show in interview
DELIVERABLES CHECKLIST
At the end of this project, I should have:
[ ] GitHub repository with clean commit history
[ ] Fully functional ETL pipeline script
[ ] PostgreSQL database with staging and analytics schemas
[ ] FastAPI service running locally
[ ] Comprehensive README with screenshots
[ ] At least 3 working API endpoints
[ ] Evidence of sort-merge-bucket join implementation
[ ] Test suite with passing tests
[ ] Personal confidence to live-demo and explain every component
SUCCESS CRITERIA
Technical Success:
Pipeline runs end-to-end without errors
API returns correct aggregated data
Code follows Python best practices (PEP 8, type hints)
SQL queries are optimized (use EXPLAIN)
Interview Success:
I can explain every architectural decision
I can walk through the code and answer technical questions
I can discuss how this would scale for enterprise use
I demonstrate growth from the previous interview mistake
LET'S BEGIN
Please now:
Recommend the best API for my scenario (Spotify, GitHub, Weather, or suggest alternative)
Create the complete step-by-step execution plan (aim for 12-15 steps)
Start teaching me Step 1 with full detail
Remember: I need to understand WHY we're doing everything, not just WHAT to do. Treat me like you're mentoring me for a career-defining project, because this is exactly that.
I'm ready to learn. Let's build something impressive together.