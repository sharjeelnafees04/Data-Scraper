"""
Kijiji Toronto - Playwright based scraper (bypasses 403)
"""

import time
import re
from playwright.sync_api import sync_playwright
from loguru import logger
from config import REQUEST_DELAY


KIJIJI_SEARCH_URLS = [
    "https://www.kijiji.ca/b-home-renovation/toronto/roofing/k0c771l1700273",
    "https://www.kijiji.ca/b-home-renovation/toronto/roof-repair/k0c771l1700273",
    "https://www.kijiji.ca/b-home-renovation/toronto/roof-inspection/k0c771l1700273",
]


class KijijiScraper:
    def __init__(self):
        self.leads = []

    def scrape(self) -> list:
        logger.info("🏠 Starting Kijiji Toronto scrape (Playwright)...")
        all_leads = []

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            context = browser.new_context(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
                locale="en-CA",
            )
            page = context.new_page()

            for url in KIJIJI_SEARCH_URLS:
                logger.info(f"Scraping: {url}")
                try:
                    page.goto(url, timeout=30000, wait_until="domcontentloaded")
                    time.sleep(3)  # Let JS load

                    # Get all listing cards
                    cards = page.query_selector_all('[data-testid="listing-card-list-item"]')

                    # Fallback selectors
                    if not cards:
                        cards = page.query_selector_all('li[class*="regularListing"]')
                    if not cards:
                        cards = page.query_selector_all('div[class*="listing"]')

                    logger.info(f"Found {len(cards)} cards on {url}")

                    for card in cards:
                        try:
                            title = card.query_selector('[class*="title"]')
                            location = card.query_selector('[class*="location"]')
                            price = card.query_selector('[class*="price"]')
                            link = card.query_selector('a[href]')

                            title_text = title.inner_text().strip() if title else ""
                            if not title_text:
                                continue

                            listing_url = ""
                            if link:
                                href = link.get_attribute("href")
                                listing_url = f"https://www.kijiji.ca{href}" if href and href.startswith("/") else href

                            lead = {
                                "source": "Kijiji Toronto",
                                "name": "",
                                "title": title_text,
                                "description": "",
                                "price": price.inner_text().strip() if price else "",
                                "address": location.inner_text().strip() if location else "Toronto, ON",
                                "postal_code": "",
                                "phone": "",
                                "email": "",
                                "listing_url": listing_url,
                                "image_path": "",
                                "lead_score": 0,
                            }
                            all_leads.append(lead)

                        except Exception as e:
                            logger.warning(f"Card parse error: {e}")
                            continue

                    # Get details from individual listings
                    for lead in all_leads:
                        if lead.get("listing_url"):
                            try:
                                page.goto(lead["listing_url"], timeout=20000, wait_until="domcontentloaded")
                                time.sleep(2)
                                content = page.content()

                                # Extract phone
                                phone_match = re.search(r"\(?\d{3}\)?[\s\-]\d{3}[\s\-]\d{4}", content)
                                if phone_match:
                                    lead["phone"] = phone_match.group()

                                # Extract email
                                email_match = re.search(r"[a-zA-Z0-9+_.-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", content)
                                if email_match:
                                    lead["email"] = email_match.group()

                                # Extract description
                                desc_el = page.query_selector('[class*="description"]')
                                if desc_el:
                                    lead["description"] = desc_el.inner_text().strip()[:300]

                            except Exception as e:
                                logger.warning(f"Detail page error: {e}")

                        time.sleep(REQUEST_DELAY)

                except Exception as e:
                    logger.error(f"Page error for {url}: {e}")

                time.sleep(REQUEST_DELAY)

            browser.close()

        logger.success(f"✅ Found {len(all_leads)} Kijiji roofing leads")
        return all_leads