from pathlib import Path
import json
import requests

from src.config import (
    BASE_URL,
    LAUNCHES_ENDPOINT,
    RAW_DATA_DIR,
    REQUEST_TIMEOUT,
)

from src.logger import logger

def fetch_products():
    """
    Fetch launch data from the SpaceX API.
    """

    url = BASE_URL + LAUNCHES_ENDPOINT

    logger.info(f"Fetching launch data from {url}")

    response = requests.get(
        url,
        timeout=REQUEST_TIMEOUT
    )

    response.raise_for_status()

    logger.info("Launch data fetched successfully.")

    return response.json()
