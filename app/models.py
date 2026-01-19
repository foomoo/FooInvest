"""
Database Models Module

This module defines the SQLAlchemy models for the application's data entities:
- Institution: Represents financial institutions or research firms.
- Report: Represents research reports collected from institutions.
- Enterprise: Represents the companies being evaluated for investment.
"""

from sqlalchemy import Column, Integer, String, Float, Text, Date, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from .database import Base
from datetime import datetime

class Institution(Base):
    """
    Represents an institution (e.g., Investment Bank, Research Firm) 
    that provides research reports.
    """
    __tablename__ = "institutions"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    type = Column(String)  # e.g., Investment Bank, Research Firm
    geography = Column(String) # e.g., Global, North America, Asia
    industry_expertise = Column(String)
    report_frequency = Column(String)
    data_accessibility = Column(String)
    
    # Score assigned during the screening process (0-100)
    # Based on Type, Geography, Expertise, Frequency, and Accessibility
    score = Column(Float, default=0.0)
    
    # Flag to indicate if this institution is selected for report collection
    # Target: Top 20 institutions
    is_selected = Column(Boolean, default=False)
    
class Report(Base):
    """
    Represents a research report collected from an institution.
    Stores metadata and extracted content.
    """
    __tablename__ = "reports"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    url = Column(String)
    file_hash = Column(String) # For duplicate detection and traceability
    release_date = Column(Date)
    language = Column(String, default="en")
    version = Column(String)
    institution_id = Column(Integer, ForeignKey("institutions.id"))
    
    # Extracted Content from the report using structured templates
    industry_conclusions = Column(Text)
    growth_forecasts = Column(Text) # e.g., GDP growth, sector growth
    risk_alerts = Column(Text)      # e.g., Geopolitical, Policy changes
    
    # Relationship to the Institution model
    institution = relationship("Institution")

class Enterprise(Base):
    """
    Represents a target enterprise (company) being evaluated.
    Stores descriptive info, calculated scores, and final recommendations.
    """
    __tablename__ = "enterprises"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    ticker = Column(String, index=True)
    sector = Column(String)
    
    # Quantitative and Qualitative Scores
    # Financial: Health, Profitability (ROE, Free Cash Flow)
    financial_score = Column(Float, default=0.0)
    
    # Valuation: DCF, Relative Valuation (P/E, EV/EBITDA)
    valuation_score = Column(Float, default=0.0)
    
    # Risk: Volatility, Geopolitical, Policy Risk (Sovereign Fund Control)
    risk_score = Column(Float, default=0.0)
    
    # ESG: Environmental, Social, Governance (Multi-source weighted)
    esg_score = Column(Float, default=0.0)
    
    # Aggregated Total Score (Weighted sum of above scores)
    total_score = Column(Float, default=0.0)
    
    # Final Recommendation: "Priority Research", "Allocatable", "Avoid"
    recommendation = Column(String) 
    
    # Investment Details
    target_position_range = Column(String) # e.g., "3-5%"
    created_at = Column(DateTime, default=datetime.utcnow)
