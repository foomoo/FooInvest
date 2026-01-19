"""
Assessment Service Module

This module handles the logic for Step 4: Enterprise Investment Value Assessment Process.
It includes methods to:
- Seed the database with target enterprises (if not already present).
- Perform quantitative screening and comprehensive scoring.
- Assign investment recommendations based on total scores.
"""

from sqlalchemy.orm import Session
from app.models import Enterprise
from app.config import settings
import random

class AssessmentService:
    """
    Service class for assessing enterprise value and generating recommendations.
    """
    def __init__(self, db: Session):
        self.db = db

    def seed_enterprises(self):
        """
        Seed the database with a list of major global enterprises.
        
        This serves as the pool of companies to be evaluated.
        """
        if self.db.query(Enterprise).count() > 0:
            return

        companies = [
            ("Apple Inc.", "AAPL", "Technology"),
            ("Microsoft Corp", "MSFT", "Technology"),
            ("Amazon.com Inc.", "AMZN", "Consumer Discretionary"),
            ("NVIDIA Corp", "NVDA", "Technology"),
            ("Alphabet Inc.", "GOOGL", "Communication Services"),
            ("Tesla Inc.", "TSLA", "Consumer Discretionary"),
            ("Meta Platforms", "META", "Communication Services"),
            ("Berkshire Hathaway", "BRK.B", "Financials"),
            ("UnitedHealth Group", "UNH", "Health Care"),
            ("Johnson & Johnson", "JNJ", "Health Care"),
            ("JPMorgan Chase", "JPM", "Financials"),
            ("Visa Inc.", "V", "Financials"),
            ("Procter & Gamble", "PG", "Consumer Staples"),
            ("Mastercard Inc.", "MA", "Financials"),
            ("Home Depot", "HD", "Consumer Discretionary"),
            ("Chevron Corp", "CVX", "Energy"),
            ("Merck & Co.", "MRK", "Health Care"),
            ("AbbVie Inc.", "ABBV", "Health Care"),
            ("PepsiCo", "PEP", "Consumer Staples"),
            ("Coca-Cola", "KO", "Consumer Staples"),
            ("Costco", "COST", "Consumer Staples"),
            ("Broadcom", "AVGO", "Technology"),
            ("Pfizer", "PFE", "Health Care"),
            ("Thermo Fisher", "TMO", "Health Care"),
            ("Walmart", "WMT", "Consumer Staples"),
            ("Bank of America", "BAC", "Financials"),
            ("McDonald's", "MCD", "Consumer Discretionary"),
            ("Salesforce", "CRM", "Technology"),
            ("Disney", "DIS", "Communication Services"),
            ("Adobe", "ADBE", "Technology"),
        ]

        for name, ticker, sector in companies:
            ent = Enterprise(name=name, ticker=ticker, sector=sector)
            self.db.add(ent)
        self.db.commit()

    def perform_assessment(self):
        """
        Calculate total scores and assign recommendations.
        
        This step executes the Enterprise Investment Value Assessment Process:
        1. **Quantitative Screening**: Tiered screening (Liquidity -> Financial Health -> Valuation -> Risk).
        2. **Qualitative Supplementation**: Assessing governance, economic moat, and tech barriers.
        3. **Comprehensive Scoring**: Weighted combination of sub-scores.
        
        The current scoring model weights:
        - Financial Score: 30% (Proxy for Financial Health/Value Investing)
        - Valuation Score: 30% (Proxy for Industry Rotation/Momentum)
        - Risk Score: 20% (Proxy for Sovereign Fund Risk Control)
        - ESG Score: 20% (Non-financial Indicator)
        
        Based on the total score, a recommendation is assigned:
        - > 80: **Priority Research** (Target Position: 3-5%)
        - > 65: **Allocatable** (Target Position: 1-2%)
        - <= 65: **Avoid** (Target Position: 0%)
        """
        enterprises = self.db.query(Enterprise).all()
        
        for ent in enterprises:
            # Weighted Score (Mock Model)
            total = (ent.financial_score * settings.WEIGHT_FINANCIAL) + \
                    (ent.valuation_score * settings.WEIGHT_VALUATION) + \
                    (ent.risk_score * settings.WEIGHT_RISK) + \
                    (ent.esg_score * settings.WEIGHT_ESG)
            
            ent.total_score = total
            
            # Tiering Logic
            if total > settings.THRESHOLD_PRIORITY:
                ent.recommendation = "Priority Research"
                ent.target_position_range = settings.POSITION_PRIORITY
            elif total > settings.THRESHOLD_ALLOCATABLE:
                ent.recommendation = "Allocatable"
                ent.target_position_range = settings.POSITION_ALLOCATABLE
            else:
                ent.recommendation = "Avoid"
                ent.target_position_range = settings.POSITION_AVOID
                
        self.db.commit()
