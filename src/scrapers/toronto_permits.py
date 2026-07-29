"""
Toronto Open Data - Building Permits Local CSV Reader
Reads downloaded CSV file directly
"""

import pandas as pd
import os
from loguru import logger

ROOFING_KEYWORDS = [
    "roof", "roofing", "shingle", "flat roof", "re-roof",
    "roof repair", "roof replacement", "skylight", "eaves",
    "soffit", "fascia", "chimney", "gutter"
]

# CSV file path
CSV_PATH = "data/building-permits-active-permits.csv"


class TorontoPermitsScraper:

    def download_csv(self) -> pd.DataFrame:
        """Load CSV from local file"""
        if not os.path.exists(CSV_PATH):
            logger.error(f"CSV file not found at: {CSV_PATH}")
            logger.error("Please download from: https://open.toronto.ca/dataset/building-permits-active-permits/")
            return pd.DataFrame()

        logger.info(f"Loading CSV from: {CSV_PATH}")
        try:
            df = pd.read_csv(
                CSV_PATH,
                encoding="utf-8",
                on_bad_lines="skip",
                low_memory=False
            )
            logger.success(f"CSV loaded! Total records: {len(df)}")
            logger.info(f"Columns found: {list(df.columns)}")
            return df
        except Exception as e:
            logger.error(f"Failed to read CSV: {e}")
            return pd.DataFrame()

    def filter_roofing(self, df: pd.DataFrame) -> list:
        """Filter roofing-related permits"""
        if df.empty:
            return []

        logger.info(f"Filtering roofing permits from {len(df)} total records...")

        # Find text columns to search in
        text_cols = []
        for col in df.columns:
            col_lower = col.lower()
            if any(k in col_lower for k in ["desc", "work", "type", "permit"]):
                text_cols.append(col)

        logger.info(f"Searching in columns: {text_cols}")

        if text_cols:
            df["_search_text"] = df[text_cols].fillna("").astype(str).agg(" ".join, axis=1).str.lower()
        else:
            df["_search_text"] = df.fillna("").astype(str).agg(" ".join, axis=1).str.lower()

        mask = df["_search_text"].str.contains("|".join(ROOFING_KEYWORDS), na=False)
        roofing_df = df[mask].copy()
        logger.success(f"Found {len(roofing_df)} roofing-related permits!")

        leads = []
        for _, row in roofing_df.iterrows():

            # ── Address ──────────────────────────────────────────────
            street_num  = str(row.get("STREET_NUM",  "")).strip()
            street_name = str(row.get("STREET_NAME", "")).strip()
            street_type = str(row.get("STREET_TYPE", "")).strip()
            street_dir  = str(row.get("STREET_DIRECTION", "")).strip()

            parts = [p for p in [street_num, street_name, street_type, street_dir]
                     if p and p.lower() != "nan"]
            address = " ".join(parts) + ", Toronto, ON" if parts else "Toronto, ON"

            # ── Contractor / Builder ──────────────────────────────────
            contractor = str(row.get("BUILDER_NAME", "")).strip()
            if contractor.lower() == "nan":
                contractor = ""

            # ── Description ──────────────────────────────────────────
            description = str(row.get("DESCRIPTION", "")).strip()
            if description.lower() == "nan":
                description = ""

            # ── Work type ────────────────────────────────────────────
            work_type = str(row.get("WORK", "")).strip()
            if work_type.lower() == "nan":
                work_type = ""

            # ── Permit type ──────────────────────────────────────────
            permit_type = str(row.get("PERMIT_TYPE", "")).strip()
            if permit_type.lower() == "nan":
                permit_type = ""

            # ── Dates ────────────────────────────────────────────────
            issue_date = str(row.get("ISSUED_DATE", "")).strip()
            if issue_date.lower() == "nan":
                issue_date = ""

            app_date = str(row.get("APPLICATION_DATE", "")).strip()
            if app_date.lower() == "nan":
                app_date = ""

            completed_date = str(row.get("COMPLETED_DATE", "")).strip()
            if completed_date.lower() == "nan":
                completed_date = ""

            # ── Status ───────────────────────────────────────────────
            status = str(row.get("STATUS", "")).strip()
            if status.lower() == "nan":
                status = ""

            # ── Cost ─────────────────────────────────────────────────
            est_cost = str(row.get("EST_CONST_COST", "")).strip()
            if est_cost.lower() == "nan":
                est_cost = ""

            # ── Postal / Ward ────────────────────────────────────────
            postal = str(row.get("POSTAL", "")).strip()
            if postal.lower() == "nan":
                postal = ""

            ward = str(row.get("WARD_GRID", "")).strip()
            if ward.lower() == "nan":
                ward = ""

            # ── Permit number ────────────────────────────────────────
            permit_num = str(row.get("PERMIT_NUM", "")).strip()
            if permit_num.lower() == "nan":
                permit_num = ""

            # ── Structure / Use ──────────────────────────────────────
            structure_type = str(row.get("STRUCTURE_TYPE", "")).strip()
            if structure_type.lower() == "nan":
                structure_type = ""

            current_use = str(row.get("CURRENT_USE", "")).strip()
            if current_use.lower() == "nan":
                current_use = ""

            # ── Lat / Lng — not in CSV, generate Maps URLs instead ───
            encoded_address = address.replace(" ", "+")
            google_maps_url    = f"https://www.google.com/maps/search/{encoded_address}"
            street_view_url    = f"https://www.google.com/maps?q={encoded_address}&layer=c"

            lead = {
                "source":           "Toronto Open Data - Building Permit",
                "permit_number":    permit_num,
                "permit_type":      permit_type,
                "structure_type":   structure_type,
                "name":             "",
                "phone":            "",
                "email":            "",
                "address":          address,
                "postal_code":      postal,
                "ward":             ward,
                "description":      description,
                "work_type":        work_type,
                "current_use":      current_use,
                "contractor":       contractor,
                "application_date": app_date,
                "issue_date":       issue_date,
                "completed_date":   completed_date,
                "status":           status,
                "estimated_cost":   est_cost,
                "google_maps_url":  google_maps_url,
                "street_view_url":  street_view_url,
                "image_path":       "",
                "lead_score":       0,
            }
            leads.append(lead)

        return leads

    def scrape(self, max_records: int = 5000) -> list:
        """Main entry point"""
        df = self.download_csv()
        if df.empty:
            return []
        return self.filter_roofing(df)