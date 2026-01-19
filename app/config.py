
class Settings:
    """
    Application Configuration Settings.
    """
    PROJECT_NAME: str = "Investment Counselor"
    VERSION: str = "1.0.0"
    
    # Database
    DATABASE_URL: str = "sqlite:///./investment.db"
    
    # Institution Screening
    INSTITUTION_BASE_SCORE: int = 50
    INSTITUTION_TYPE_BONUS: int = 20
    INSTITUTION_GLOBAL_BONUS: int = 20
    INSTITUTION_SELECTION_LIMIT: int = 20
    
    # Assessment Scoring Weights
    WEIGHT_FINANCIAL: float = 0.30
    WEIGHT_VALUATION: float = 0.30
    WEIGHT_RISK: float = 0.20
    WEIGHT_ESG: float = 0.20
    
    # Recommendation Thresholds
    THRESHOLD_PRIORITY: float = 80.0
    THRESHOLD_ALLOCATABLE: float = 65.0
    
    # Target Positions
    POSITION_PRIORITY: str = "3-5%"
    POSITION_ALLOCATABLE: str = "1-2%"
    POSITION_AVOID: str = "0%"

settings = Settings()
