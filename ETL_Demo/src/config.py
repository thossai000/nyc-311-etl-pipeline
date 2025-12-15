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