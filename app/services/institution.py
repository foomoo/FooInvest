"""
Institution Service Module

This module handles the logic for Step 1: Institution Screening & List Finalization.
It includes methods to:
- Seed the database with a pool of candidate institutions.
- Score institutions based on defined criteria (type, geography, etc.).
- Filter and select the final list of institutions for report collection.
"""

from sqlalchemy.orm import Session
from app.models import Institution
from app.config import settings
from typing import List
import random

class InstitutionService:
    """
    Service class for managing Institution data and screening logic.
    """
    def __init__(self, db: Session):
        self.db = db

    def seed_institutions(self):
        """
        Seed the database with a predefined list of candidate institutions.
        
        This serves as the initial 'Candidate Pool' (>= 30 institutions).
        It checks if institutions already exist to avoid duplicates.
        """
        if self.db.query(Institution).count() > 0:
            return

        # List of candidates with (Name, Type, Geography)
        candidates = [
            ("Goldman Sachs", "Investment Bank", "Global"),
            ("Morgan Stanley", "Investment Bank", "Global"),
            ("J.P. Morgan", "Investment Bank", "Global"),
            ("BlackRock", "Asset Manager", "Global"),
            ("Vanguard", "Asset Manager", "Global"),
            ("Fidelity", "Asset Manager", "Global"),
            ("UBS", "Investment Bank", "Global"),
            ("Credit Suisse", "Investment Bank", "Global"),
            ("Deutsche Bank", "Investment Bank", "Global"),
            ("Barclays", "Investment Bank", "Global"),
            ("Citi", "Investment Bank", "Global"),
            ("HSBC", "Investment Bank", "Global"),
            ("BNP Paribas", "Investment Bank", "Global"),
            ("Societe Generale", "Investment Bank", "Global"),
            ("Nomura", "Investment Bank", "Asia"),
            ("Daiwa", "Investment Bank", "Asia"),
            ("Macquarie", "Investment Bank", "Australia"),
            ("RBC Capital Markets", "Investment Bank", "North America"),
            ("Wells Fargo", "Investment Bank", "North America"),
            ("BofA Securities", "Investment Bank", "North America"),
            ("Morningstar", "Research Firm", "Global"),
            ("Bloomberg Intelligence", "Research Firm", "Global"),
            ("S&P Global", "Research Firm", "Global"),
            ("Moody's", "Research Firm", "Global"),
            ("Fitch Ratings", "Research Firm", "Global"),
            ("Bernstein", "Research Firm", "Global"),
            ("Evercore ISI", "Research Firm", "North America"),
            ("Jefferies", "Investment Bank", "Global"),
            ("Piper Sandler", "Investment Bank", "North America"),
            ("Raymond James", "Investment Bank", "North America"),
        ]

        for name, type_, geography in candidates:
            inst = Institution(
                name=name,
                type=type_,
                geography=geography,
                industry_expertise="General", # Default
                report_frequency="High",      # Default
                data_accessibility="High",    # Default
                score=0.0
            )
            self.db.add(inst)
        self.db.commit()

    def score_institutions(self):
        """
        Score institutions based on the 5 key criteria defined in the mission:
        1. Institution Type (e.g., Investment Bank vs. Research Firm)
        2. Geographical Coverage (Global vs. Regional)
        3. Industry Expertise (Depth of sector coverage)
        4. Report Frequency (Update cadence)
        5. Data Accessibility (Ease of automated retrieval)
        
        The goal is to rank institutions to select the top 20 for the final pool.
        
        Current implementation uses a mock scoring logic with random variations.
        TODO: Implement real scoring logic based on actual metadata and historical performance.
        """
        institutions = self.db.query(Institution).all()
        for inst in institutions:
            # Base score initialization
            base_score = settings.INSTITUTION_BASE_SCORE
            
            # Bonus for specific types
            if inst.type == "Investment Bank":
                base_score += settings.INSTITUTION_TYPE_BONUS
            
            # Bonus for global coverage
            if inst.geography == "Global":
                base_score += settings.INSTITUTION_GLOBAL_BONUS
            
            # Add random variation to simulate different attributes
            inst.score = base_score + random.randint(0, 10)
        
        self.db.commit()

    def finalize_list(self, limit: int = settings.INSTITUTION_SELECTION_LIMIT) -> List[Institution]:
        """
        Filter down the candidate pool to a final list of top-scoring institutions.
        
        Args:
            limit (int): The number of institutions to select (default: 20).
            
        Returns:
            List[Institution]: The list of selected institutions.
        """
        # Reset previous selections
        self.db.query(Institution).update({Institution.is_selected: False})
        
        # Select top N institutions by score
        top_institutions = self.db.query(Institution).order_by(Institution.score.desc()).limit(limit).all()
        
        # Mark them as selected
        for inst in top_institutions:
            inst.is_selected = True
        
        self.db.commit()
        return top_institutions
