import os
from pathlib import Path

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Data directories
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
EXTERNAL_DATA_DIR = DATA_DIR / "external"

# Reports directories
REPORTS_DIR = PROJECT_ROOT / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"
DASHBOARD_REPORTS_DIR = REPORTS_DIR / "dashboard"

# File paths
RAW_DATA_FILE = RAW_DATA_DIR / "superstore.csv"
PROCESSED_DATA_FILE = PROCESSED_DATA_DIR / "superstore_cleaned.csv"

# Configuration settings
DATE_FORMAT = "%Y-%m-%d"
RANDOM_STATE = 42

# Ensure directories exist
def _ensure_directories():
    directories = [
        DATA_DIR, RAW_DATA_DIR, PROCESSED_DATA_DIR, EXTERNAL_DATA_DIR,
        REPORTS_DIR, FIGURES_DIR, DASHBOARD_REPORTS_DIR
    ]
    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)

_ensure_directories()
