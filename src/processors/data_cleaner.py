import pandas as pd
import re
from loguru import logger


class DataCleaner:
    def clean(self, leads: list) -> list:
        logger.info("🧹 Cleaning data...")

        if not leads:
            logger.warning("No leads to clean")
            return []

        df = pd.DataFrame(leads)

        # Add missing columns if not present
        for col in ["phone", "email", "address"]:
            if col not in df.columns:
                df[col] = ""

        df.drop_duplicates(subset=["address", "phone"], keep="first", inplace=True)
        df["phone"] = df["phone"].apply(self._clean_phone)
        df["email"] = df["email"].apply(self._clean_email)
        df["address"] = df["address"].apply(self._clean_address)
        df.fillna("", inplace=True)

        logger.success(f"✅ Clean leads: {len(df)}")
        return df.to_dict("records")

    def _clean_phone(self, phone: str) -> str:
        if not phone:
            return ""
        digits = re.sub(r"\D", "", str(phone))
        if len(digits) == 10:
            return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
        elif len(digits) == 11 and digits[0] == "1":
            return f"+1 ({digits[1:4]}) {digits[4:7]}-{digits[7:]}"
        return phone

    def _clean_email(self, email: str) -> str:
        if not email:
            return ""
        email = str(email).strip().lower()
        pattern = r"[a-zA-Z0-9+_.-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
        match = re.search(pattern, email)
        return match.group() if match else ""

    def _clean_address(self, address: str) -> str:
        if not address:
            return ""
        return str(address).strip().title()