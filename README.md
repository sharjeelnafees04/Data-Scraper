# 🏠 Toronto Roofing Leads Scraper

A comprehensive data scraping tool that collects roofing leads from Toronto Building Permits and Kijiji, with automated data cleaning, lead scoring, and Google Maps integration.

## 📋 Features

- **Toronto Building Permits**: Filters roofing-related permits from Toronto Open Data
- **Kijiji Scraper**: Extracts roofing service listings using Playwright
- **Data Cleaning**: Automatically formats phone numbers, emails, and addresses
- **Lead Scoring**: Rates leads based on data completeness (0-100 score)
- **Google Maps Integration**: Generates Google Maps and Street View URLs for each property
- **CSV Export**: Exports cleaned and scored leads with timestamps

## 🛠️ Tech Stack

- **Python 3.8+**
- **Pandas**: Data processing and CSV handling
- **Playwright**: Web scraping (bypasses 403 errors)
- **BeautifulSoup4**: HTML parsing
- **Loguru**: Advanced logging
- **Rich**: Beautiful console output
- **python-dotenv**: Environment variable management

## 📦 Installation

1. **Clone the repository**
```bash
git clone https://github.com/sharjeelnafees04/Data-Scraper.git
cd Data-Scraper
```

2. **Create virtual environment**
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
playwright install chromium
```

4. **Set up environment variables**
Create a `.env` file in the root directory:
```env
GOOGLE_API_KEY=your_google_api_key_here
GOOGLE_CX=your_custom_search_engine_id_here
```

5. **Download Toronto Building Permits CSV**
- Download from: [Toronto Open Data - Building Permits](https://open.toronto.ca/dataset/building-permits-active-permits/)
- Place the CSV file at: `data/building-permits-active-permits.csv`

## 🚀 Usage

Run the main scraper:
```bash
python main.py
```

The script will:
1. Load Toronto building permits from local CSV
2. Filter roofing-related permits
3. Scrape Kijiji for roofing services
4. Generate Google Maps URLs for each address
5. Clean and format all data
6. Score leads based on data completeness
7. Export to CSV in `output/leads/` directory

## 📊 Output Format

The exported CSV includes:

| Field | Description |
|-------|-------------|
| `lead_score` | Quality score (0-100) |
| `source` | Data source (Toronto Permits / Kijiji) |
| `permit_number` | Building permit number |
| `address` | Full property address |
| `phone` | Contact phone number |
| `email` | Contact email |
| `description` | Work description |
| `contractor` | Contractor/builder name |
| `issue_date` | Permit issue date |
| `google_maps_url` | Direct Google Maps link |
| `street_view_url` | Google Street View link |
| And more... | |

## 📁 Project Structure

```
toronto-roofing-leads/
├── src/
│   ├── scrapers/
│   │   ├── toronto_permits.py    # Toronto Open Data scraper
│   │   ├── kijiji_scraper.py     # Kijiji scraper (Playwright)
│   │   └── property_images.py    # Google Maps URL generator
│   ├── processors/
│   │   ├── data_cleaner.py       # Data cleaning & formatting
│   │   └── lead_scorer.py        # Lead quality scoring
│   └── exporters/
│       └── csv_exporter.py       # CSV export functionality
├── data/                          # Input CSV files
├── output/
│   ├── leads/                     # Exported CSV files
│   └── images/                    # Property images (optional)
├── logs/                          # Application logs
├── main.py                        # Main entry point
├── config.py                      # Configuration settings
├── requirements.txt               # Python dependencies
└── .env                           # Environment variables (not tracked)
```

## ⚙️ Configuration

Edit `config.py` to customize:

```python
# Scraper Settings
REQUEST_DELAY = 2      # Seconds between requests
MAX_RETRIES = 3        # Retry attempts
TIMEOUT = 30           # Request timeout

# Lead Scoring Weights
SCORING_WEIGHTS = {
    "has_phone": 30,
    "has_email": 20,
    "has_address": 25,
    "has_image": 15,
    "recent_permit": 10,
}
```

## 🔧 Lead Scoring System

Leads are scored based on data completeness:
- **Phone number available**: +30 points
- **Email available**: +20 points
- **Address available**: +25 points
- **Image/Maps URL available**: +15 points
- **Recent permit**: +10 points

**Maximum Score**: 100 points

## 📝 Logging

- All operations are logged to `logs/scraper.log`
- Console output uses Rich library for beautiful formatting
- Automatic log rotation at 10 MB

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first.

## ⚠️ Disclaimer

This tool is for educational and business lead generation purposes only. Always respect website terms of service and robots.txt files.

## 📄 License

MIT License - feel free to use this project for commercial purposes.

## 👤 Author

**Sharjeel Nafees**
- GitHub: [@sharjeelnafees04](https://github.com/sharjeelnafees04)

---

⭐ Star this repo if you find it helpful!
