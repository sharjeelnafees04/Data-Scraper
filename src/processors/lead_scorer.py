"""
Lead Quality Scorer
"""

from config import SCORING_WEIGHTS
from loguru import logger


class LeadScorer:
    def score(self, leads: list) -> list:
        logger.info("⭐ Scoring leads...")
        for lead in leads:
            score = 0
            if lead.get("phone"):
                score += SCORING_WEIGHTS["has_phone"]
            if lead.get("email"):
                score += SCORING_WEIGHTS["has_email"]
            if lead.get("address"):
                score += SCORING_WEIGHTS["has_address"]
            if lead.get("image_path"):
                score += SCORING_WEIGHTS["has_image"]
            if lead.get("issue_date") or lead.get("source") == "Toronto Open Data - Building Permit":
                score += SCORING_WEIGHTS["recent_permit"]
            lead["lead_score"] = score

        leads.sort(key=lambda x: x["lead_score"], reverse=True)
        logger.success(f"✅ Top lead score: {leads[0]['lead_score'] if leads else 0}")
        return leads