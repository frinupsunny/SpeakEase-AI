import datetime
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from backend.app.config import settings
from backend.app.database.session import engine, Base, SessionLocal
from backend.app.api.assessment_routes import ensure_questions_seeded

# Import routers
from backend.app.api.auth_routes import router as auth_router, ensure_default_users_seeded
from backend.app.api.student_routes import router as student_router
from backend.app.api.assessment_routes import router as assessment_router
from backend.app.api.ai_routes import router as ai_router
from backend.app.api.intervention_routes import router as intervention_router, seed_demo_cycles
from backend.app.api.progress_routes import router as progress_router
from backend.app.database.models import User, Assessment

# Initialize Tables
Base.metadata.create_all(bind=engine)

def ensure_schema_migrations():
    with engine.connect() as conn:
        try:
            columns = [c[1] for c in conn.execute(text("PRAGMA table_info(student_interventions)")).fetchall()]
            if columns and "cycle_number" not in columns:
                conn.execute(text("ALTER TABLE student_interventions ADD COLUMN cycle_number INTEGER DEFAULT 1"))
            if columns and "difficulty_level" not in columns:
                conn.execute(text("ALTER TABLE student_interventions ADD COLUMN difficulty_level VARCHAR(50) DEFAULT 'Foundation (Tier 1)'"))
            conn.commit()
        except Exception as e:
            print(f"Migration check notice: {e}")

ensure_schema_migrations()

# Seed Initial System Data
def init_db_data():
    db = SessionLocal()
    try:
        # Seed standard research questionnaire questions
        ensure_questions_seeded(db)
        ensure_default_users_seeded(db)
        
        # Ensure default student (Alex Morgan) has pristine multi-cycle records seeded if assessments are empty
        student = db.query(User).filter(User.email == "student@university.edu").first()
        if student:
            has_assessments = db.query(Assessment).filter(Assessment.student_id == student.id).first()
            if not has_assessments:
                seed_demo_cycles(current_user=student, db=db)
    except Exception as e:
        print(f"Error seeding DB: {e}")
    finally:
        db.close()

init_db_data()

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.PROJECT_VERSION,
    description="Research prototype API for AI-Driven Identification of Root Causes of Public Speaking Anxiety and Personalized Intervention."
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Friendly error handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={
            "error": "A server error occurred while processing the request.",
            "detail": str(exc),
            "timestamp": datetime.datetime.utcnow().isoformat()
        }
    )

# Include Routers under /api
app.include_router(auth_router, prefix=settings.API_PREFIX)
app.include_router(student_router, prefix=settings.API_PREFIX)
app.include_router(assessment_router, prefix=settings.API_PREFIX)
app.include_router(ai_router, prefix=settings.API_PREFIX)
app.include_router(intervention_router, prefix=settings.API_PREFIX)
app.include_router(progress_router, prefix=settings.API_PREFIX)

@app.get("/")
def root():
    return {
        "title": settings.PROJECT_NAME,
        "version": settings.PROJECT_VERSION,
        "status": "operational",
        "documentation": "/docs",
        "disclaimer": "This is an academic research prototype and does not provide clinical or medical diagnoses."
    }

@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.datetime.utcnow().isoformat(),
        "database": "connected"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.app.main:app", host="0.0.0.0", port=8000, reload=True)
