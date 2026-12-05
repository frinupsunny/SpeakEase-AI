import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DEFAULT_DB_PATH = os.path.join(BASE_DIR, "anxiety_research.db").replace("\\", "/")

class Settings:
    PROJECT_NAME: str = "AI-Driven Public Speaking Anxiety Research Platform"
    PROJECT_VERSION: str = "1.0.0"
    API_PREFIX: str = "/api"
    SECRET_KEY: str = os.getenv("SECRET_KEY", "academic-anxiety-research-secret-token-key-2026")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 120  # 2 hours session time limit
    
    # Database URL: default SQLite with absolute path for reliable resolution across directories
    DATABASE_URL: str = os.getenv("DATABASE_URL", f"sqlite:///{DEFAULT_DB_PATH}")
    
    # CORS
    CORS_ORIGINS: list = [
        "http://localhost:5173",
        "http://localhost:3000",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:3000",
        "*"
    ]
    
    # Research Thresholds (Configurable)
    SCORE_THRESHOLDS = {
        "very_low": (0, 20),
        "low": (21, 40),
        "moderate": (41, 60),
        "high": (61, 80),
        "very_high": (81, 100)
    }

settings = Settings()
