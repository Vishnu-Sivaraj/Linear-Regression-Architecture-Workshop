import os
from dotenv import load_dotenv

load_dotenv()
DB_URL = os.getenv("DATABASE_URL")

THRESHOLDS = {
    "alert_multiplier": 1.5,
    "error_multiplier": 3.0,
    "duration": 6,
    "interval": 2
}