"""
CSV Exporter - All fields including Maps URLs
"""

import os
import pandas as pd
from datetime import datetime
from loguru import logger
from config import LEADS_DIR


class CSVExporter:
    def __init__(self):
        os.makedirs(LEADS_DIR, exist_ok=True)

    def export(self, leads: list) -> str:
        if not leads:
            logger.warning("No leads to export")
            return ""

        df = pd.DataFrame(leads)

        # Desired column order
        desired_cols = [
            "lead_score",
            "source",
            "permit_number",
            "permit_type",
            "structure_type",
            "name",
            "phone",
            "email",
            "address",
            "postal_code",
            "ward",
            "description",
            "work_type",
            "current_use",
            "contractor",
            "application_date",
            "issue_date",
            "completed_date",
            "status",
            "estimated_cost",
            "google_maps_url",
            "street_view_url",
            "image_path",
        ]

        # Only keep columns that exist in dataframe
        cols = [c for c in desired_cols if c in df.columns]
        df = df[cols]

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = os.path.join(LEADS_DIR, f"toronto_roofing_leads_{timestamp}.csv")
        df.to_csv(filename, index=False)
        logger.success(f"Exported {len(df)} leads to: {filename}")
        return filename