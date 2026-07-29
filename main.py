"""
Toronto Roofing Leads Scraper - Main Entry Point
"""

import os
from loguru import logger
from rich.console import Console
from rich.table import Table

from src.scrapers.toronto_permits import TorontoPermitsScraper
from src.scrapers.kijiji_scraper import KijijiScraper
from src.scrapers.property_images import PropertyImageScraper
from src.processors.data_cleaner import DataCleaner
from src.processors.lead_scorer import LeadScorer
from src.exporters.csv_exporter import CSVExporter
from config import LOGS_DIR

# Setup
os.makedirs(LOGS_DIR, exist_ok=True)
logger.add(f"{LOGS_DIR}/scraper.log", rotation="10 MB")
console = Console()


def main():
    console.print("\n[bold green]🏠 Toronto Roofing Leads Scraper[/bold green]")
    console.print("[cyan]Starting all scrapers...[/cyan]\n")

    all_leads = []

    # 1. Toronto Building Permits
    try:
        permits_scraper = TorontoPermitsScraper()
        permit_leads = permits_scraper.scrape(max_records=2000)
        all_leads.extend(permit_leads)
        console.print(f"[green]✅ Permits: {len(permit_leads)} leads[/green]")
    except Exception as e:
        logger.error(f"Permits scraper failed: {e}")

    # 2. Kijiji
    try:
        kijiji_scraper = KijijiScraper()
        kijiji_leads = kijiji_scraper.scrape()
        all_leads.extend(kijiji_leads)
        console.print(f"[green]✅ Kijiji: {len(kijiji_leads)} leads[/green]")
    except Exception as e:
        logger.error(f"Kijiji scraper failed: {e}")

    # 3. Fetch Property Images
    if all_leads:
        try:
            img_scraper = PropertyImageScraper()
            all_leads = img_scraper.fetch_images_for_leads(all_leads)
            console.print(f"[green]✅ Images fetched[/green]")
        except Exception as e:
            logger.error(f"Image scraper failed: {e}")

    # 4. Clean Data
    cleaner = DataCleaner()
    all_leads = cleaner.clean(all_leads)

    # 5. Score Leads
    scorer = LeadScorer()
    all_leads = scorer.score(all_leads)

    # 6. Export
    exporter = CSVExporter()
    output_file = exporter.export(all_leads)

    # Summary Table
    table = Table(title="📊 Scraping Summary")
    table.add_column("Metric", style="cyan")
    table.add_column("Value", style="green")
    table.add_row("Total Leads", str(len(all_leads)))
    table.add_row("With Phone", str(sum(1 for l in all_leads if l.get("phone"))))
    table.add_row("With Email", str(sum(1 for l in all_leads if l.get("email"))))
    table.add_row("With Images", str(sum(1 for l in all_leads if l.get("image_path"))))
    table.add_row("Output File", output_file)
    console.print(table)


if __name__ == "__main__":
    main()