"""
Report Service Module

This module handles the logic for Step 2: Report Collection & Content Extraction.
It includes methods to:
- Simulate the collection of research reports from selected institutions.
- Extract structured content (mocked) from reports.
- Retrieve collected reports from the database.
"""

from sqlalchemy.orm import Session
from app.models import Report, Institution
import datetime

class ReportService:
    """
    Service class for managing Report collection and extraction.
    """
    def __init__(self, db: Session):
        self.db = db

    def mock_collect_reports(self):
        """
        Simulate the process of collecting reports for selected institutions.
        
        In the full implementation, this step involves:
        1. **Data Source Categorization**: Targeting public reports, filings, and prospectuses.
        2. **Capture & Storage**: Recording metadata (release date, version, language, URL/PDF hash).
        3. **Information Extraction**: Using structured templates to extract:
            - Industry conclusions
            - Growth rate forecasts
            - Risk alerts
            - Rating changes
            - Index rules
            
        Current Mock Behavior:
        - Identifies selected institutions.
        - Checks for existing reports.
        - Creates a mock report with simulated extracted content.
        
        TODO: Replace with actual web scraping or API integration to fetch real PDF/Text reports.
        TODO: Implement PDF parsing (e.g., PyPDF2, OCR) and NLP extraction logic (e.g., LLMs).
        """
        selected_institutions = self.db.query(Institution).filter(Institution.is_selected == True).all()
        
        for inst in selected_institutions:
            # Skip if report already exists for this institution
            if self.db.query(Report).filter(Report.institution_id == inst.id).count() > 0:
                continue
                
            # Create a mock report
            report = Report(
                title=f"Global Equity Outlook 2026 - {inst.name}",
                url=f"https://www.{inst.name.lower().replace(' ', '')}.com/research/2026-outlook",
                release_date=datetime.date.today(),
                institution_id=inst.id,
                # Mock Extracted Data
                industry_conclusions="Tech sector expected to outperform due to AI adoption.",
                growth_forecasts="Global GDP growth 3.2%",
                risk_alerts="Geopolitical tensions in Middle East.",
                version="1.0"
            )
            self.db.add(report)
        
        self.db.commit()

    def get_reports(self):
        """
        Retrieve all collected reports from the database.
        
        Returns:
            List[Report]: A list of Report objects.
        """
        return self.db.query(Report).all()
