"""
Property Images - Address se Google Street View URL generate karo
Network issue hai toh URL CSV mein save karo - browser mein khulengi
"""

import os
import time
import requests
from loguru import logger
from config import IMAGES_DIR, GOOGLE_API_KEY
import hashlib
from geopy.geocoders import Nominatim
from geopy.exc import GeocoderTimedOut


class PropertyImageScraper:
    def __init__(self):
        os.makedirs(IMAGES_DIR, exist_ok=True)
        self.geocoder = Nominatim(user_agent="toronto-roofing-leads-1.0")
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0"
        })
        self._cache = {}  # address -> (lat, lng)

    def geocode_address(self, address: str) -> tuple:
        """Convert address to lat/lng using free Nominatim"""
        if address in self._cache:
            return self._cache[address]
        try:
            location = self.geocoder.geocode(address, timeout=10)
            if location:
                result = (location.latitude, location.longitude)
                self._cache[address] = result
                return result
        except GeocoderTimedOut:
            logger.warning(f"Geocoder timeout for: {address}")
        except Exception as e:
            logger.warning(f"Geocode error: {e}")
        return (None, None)

    def get_street_view_url(self, address: str) -> str:
        """
        Generate Google Street View URL for the address.
        Since direct API calls are blocked, we generate a clickable URL
        that opens in browser.
        """
        if not address or address == "Toronto, ON":
            return ""
        encoded = address.replace(" ", "+")
        # This URL opens directly in browser - no API key needed
        url = f"https://www.google.com/maps?q={encoded}&layer=c&cbll=0,0"
        return url

    def get_static_map_url(self, address: str) -> str:
        """Generate Google Maps static embed URL"""
        if not address or address == "Toronto, ON":
            return ""
        encoded = address.replace(" ", "+")
        return f"https://maps.google.com/maps?q={encoded}&output=embed"

    def fetch_images_for_leads(self, leads: list) -> list:
        """
        Since external APIs are blocked on this network,
        we generate clickable Google Maps + Street View URLs
        that can be opened in browser
        """
        logger.info(f"Generating map URLs for {len(leads)} leads...")
        success = 0

        for i, lead in enumerate(leads):
            address = lead.get("address", "")
            if address and address != "Toronto, ON":
                # Google Street View URL (opens in browser)
                street_view_url = f"https://www.google.com/maps?q={address.replace(' ', '+')}&layer=c"
                lead["image_path"] = street_view_url
                lead["google_maps_url"] = f"https://www.google.com/maps/search/{address.replace(' ', '+')}"
                success += 1

            if i % 1000 == 0:
                logger.info(f"  Progress: {i}/{len(leads)} | URLs generated: {success}")

        logger.success(f"Map URLs generated: {success}/{len(leads)}")
        return leads