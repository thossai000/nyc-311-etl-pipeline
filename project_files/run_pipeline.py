"""ETL pipeline orchestrator - runs extract, load, transform in sequence."""
import logging
import os
import sys
import time
from pathlib import Path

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


def run_pipeline():
    """Run the full ETL pipeline. Returns True on success."""
    start_time = time.time()
    logger.info("Starting ETL pipeline")
    
    try:
        # Extract
        logger.info("Step 1/3: Extracting from NYC 311 API...")
        from ETL_Demo.src.extract.fetch_311 import NYC311Extractor
        
        extractor = NYC311Extractor()
        json_file = extractor.extract(
            days_back=int(os.getenv("API_DAYS_BACK", "30")),
            max_records=int(os.getenv("API_MAX_RECORDS", "20000"))
        )
        
        if not json_file:
            logger.error("Extraction failed")
            return False
        
        # Load
        logger.info("Step 2/3: Loading to PostgreSQL staging...")
        from ETL_Demo.src.load.bulk_load import BulkLoader
        
        loader = BulkLoader()
        rows_loaded = loader.load_json_file(json_file)
        logger.info(f"Loaded {rows_loaded} rows to staging")
        
        # Transform
        logger.info("Step 3/3: Transforming to analytics...")
        from ETL_Demo.src.transform.process import DataTransformer
        
        transformer = DataTransformer()
        transformer.run_full_transform()
        
        # Summary
        elapsed = time.time() - start_time
        staging_count = loader.get_staging_count()
        
        logger.info(f"Pipeline complete in {elapsed:.1f}s")
        logger.info(f"Staging table: {staging_count} rows")
        logger.info("Start API: uvicorn ETL_Demo.src.api.main:app --port 8000")
        
        return True
        
    except Exception as e:
        logger.error(f"Pipeline failed: {e}", exc_info=True)
        return False


if __name__ == "__main__":
    success = run_pipeline()
    sys.exit(0 if success else 1)
