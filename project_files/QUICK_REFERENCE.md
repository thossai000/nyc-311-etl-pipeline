# ETL Demo Quick Reference Card
## Keep This Open During Your Interview

---

## STARTUP COMMANDS

```powershell
# Navigate to project
cd C:\Users\thoss\OneDrive\Desktop\2025\VSCode code\ETLdemo

# Activate environment
.\venv\Scripts\Activate

# Run full pipeline
python run_pipeline.py

# Start API
uvicorn src.api.main:app --port 8000
```

---

## KEY URLs

| URL | What It Shows |
|-----|---------------|
| http://localhost:8000/docs | Swagger UI (IMPRESSIVE) |
| http://localhost:8000/health | Health check |
| http://localhost:8000/stats/summary | Summary metrics |
| http://localhost:8000/data-quality | Pipeline quality report |

---

## KEY FILES TO SHOW

| File | What to Highlight |
|------|-------------------|
| `src/load/bulk_load.py` | COPY command (lines 80-100) |
| `src/transform/process.py` | Sort-merge-bucket join (lines 120-180) |
| `src/api/main.py` | Connection pooling, Pydantic models |
| `sql/03_analytics_tables.sql` | Star schema design |

---

## TALKING POINT CHEAT SHEET

### On COPY Command:
> "COPY achieves 100,000 rows/second versus 500 for INSERT. Critical for supply chain volumes."

### On Sort-Merge-Bucket Join:
> "Partition by hash, sort within buckets, merge across. Memory-efficient for large datasets."

### On Staging vs Analytics:
> "Staging preserves raw data for audit and reprocessing. Analytics is typed and optimized for queries."

### On Connection Pooling:
> "Pool maintains 2-10 connections. Reduces overhead from 100ms to 1ms per request."

### On Supply Chain Relevance:
> "Service requests = purchase orders. Response time = lead time. Agencies = vendors."

---

## IF SOMETHING BREAKS

### API Won't Start
```powershell
# Check if port is in use
netstat -ano | findstr :8000
# Kill the process
taskkill /PID [PID] /F
```

### Database Connection Error
```powershell
# Check PostgreSQL is running
Get-Service postgresql*
Start-Service postgresql-x64-16
```

### No Data Showing
```powershell
# Re-run pipeline
python run_pipeline.py
```

---

## CLOSING STATEMENT

> "This project demonstrates the ETL patterns I'd apply to Northrop Grumman's supply chain data—bulk loading for performance, proper schema separation for audit, and API exposure for self-service analytics. I'm ready to bring this same rigor to the Palmdale team."

---

**BREATHE. YOU PREPARED. YOU'VE GOT THIS.**

