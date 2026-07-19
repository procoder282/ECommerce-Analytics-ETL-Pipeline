from pathlib import Path

# -------------------------------
# Project Paths
# -------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

DATABASE_DIR = PROJECT_ROOT / "database"
LOG_DIR = PROJECT_ROOT / "logs"

# -------------------------------
# SpaceX API
# -------------------------------

BASE_URL = "https://dummyjson.com"

PRODUCTS_ENDPOINT = "/products"
USERS_ENDPOINT = "/users"
CARTS_ENDPOINT = "/carts"

# -------------------------------
# Request Settings
# -------------------------------

REQUEST_TIMEOUT = 30