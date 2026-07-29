import os
from dotenv import load_dotenv

load_dotenv()

# API Keys
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GOOGLE_CX = os.getenv("GOOGLE_CX")  # Custom Search Engine ID

# Toronto Open Data
TORONTO_OPEN_DATA_BASE_URL = "https://ckan0.cf.opendata.inter.prod-toronto.ca"
BUILDING_PERMITS_RESOURCE_ID = "26522e76-4a08-4e47-a216-27b18e94f0e7"

# Scraper Settings
REQUEST_DELAY = 2  # seconds between requests
MAX_RETRIES = 3
TIMEOUT = 30

# Output
OUTPUT_DIR = "output"
LEADS_DIR = "output/leads"
IMAGES_DIR = "output/images"
LOGS_DIR = "logs"

# Lead Scoring Weights
SCORING_WEIGHTS = {
    "has_phone": 30,
    "has_email": 20,
    "has_address": 25,
    "has_image": 15,
    "recent_permit": 10,
}