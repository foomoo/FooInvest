"""
Investment Counselor - Main Application Entry Point

This module initializes the FastAPI application, configures the database, 
sets up static/template files, and defines the API routes.

It orchestrates the 5-step investment evaluation process:
1. Institution Screening
2. Report Collection
3. Indicator Construction
4. Value Assessment
5. Final Delivery
"""

import logging
from fastapi import FastAPI, Depends, BackgroundTasks
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.requests import Request
from sqlalchemy.orm import Session
import os
from . import models, database
from .services.institution import InstitutionService
from .services.report import ReportService
from .services.indicator import IndicatorService
from .services.assessment import AssessmentService
from .services.delivery import DeliveryService

# Configure Logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

# Create database tables if they don't exist
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Investment Counselor")

# Ensure directories exist
os.makedirs("app/static", exist_ok=True)
os.makedirs("app/templates", exist_ok=True)

# Mount static files (CSS, JS, Images)
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Configure Jinja2 templates
templates = Jinja2Templates(directory="app/templates")

def get_db():
    """
    Dependency to get a database session.
    """
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root(request: Request):
    """
    Serve the main dashboard page.
    """
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/api/run-analysis")
def run_analysis(background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    """
    Trigger the full investment analysis pipeline.
    
    This endpoint executes the 5-step mission process sequentially:
    1. Institution Screening: Seed and select top institutions.
    2. Report Collection: Simulate report gathering.
    3. Enterprise Seeding: Populate target companies.
    4. Indicator Calculation: Compute financial/non-financial scores.
    5. Assessment: Calculate total scores and recommendations.
    
    Note: In a real-world scenario, this should likely be offloaded to a background worker (Celery/Redis),
    but for this local app, it runs synchronously (or could use BackgroundTasks for non-blocking).
    """
    logger.info("Starting Investment Analysis Pipeline...")
    
    try:
        # 1. Institution Screening
        logger.info("Step 1: Institution Screening & List Finalization")
        inst_service = InstitutionService(db)
        inst_service.seed_institutions()
        inst_service.score_institutions()
        inst_service.finalize_list()
        
        # 2. Report Collection
        logger.info("Step 2: Report Collection & Content Extraction")
        report_service = ReportService(db)
        report_service.mock_collect_reports()
        
        # 3. & 4. Assessment (Seeding & Scoring)
        logger.info("Step 3 & 4: Indicator System & Value Assessment")
        assess_service = AssessmentService(db)
        assess_service.seed_enterprises()
        
        indicator_service = IndicatorService(db)
        indicator_service.calculate_all_indicators()
        
        assess_service.perform_assessment()
        
        logger.info("Analysis Pipeline Completed Successfully.")
        return {"status": "Analysis completed"}
        
    except Exception as e:
        logger.error(f"Analysis Pipeline Failed: {e}")
        return {"status": "failed", "error": str(e)}

@app.get("/api/institutions")
def get_institutions(db: Session = Depends(get_db)):
    """
    API to retrieve the final list of selected institutions.
    """
    inst_service = InstitutionService(db)
    return inst_service.get_final_list()

@app.get("/api/reports")
def get_reports(db: Session = Depends(get_db)):
    """
    API to retrieve collected research reports.
    """
    report_service = ReportService(db)
    return report_service.get_reports()

@app.get("/api/results")
def get_results(db: Session = Depends(get_db)):
    """
    API to retrieve the final top 20 investment recommendations.
    """
    delivery_service = DeliveryService(db)
    return delivery_service.generate_final_output()

@app.get("/health")
def health_check():
    """
    Simple health check endpoint.
    """
    return {"status": "ok"}
