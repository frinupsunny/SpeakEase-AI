from typing import Dict, Any, List
from fastapi import APIRouter, Depends, Body
from sqlalchemy.orm import Session
from backend.app.database.session import get_db
from backend.app.database.models import User, Assessment, FactorScore, SpeechAnalysis
from backend.app.schemas.all_schemas import CoachQuery, CoachResponse, AIThemeOut, SpeechAnalysisOut
from backend.app.api.auth_routes import get_current_user
from backend.app.ai.nlp_analyzer import analyze_reflection_text
from backend.app.services.speech_service import analyze_speech_audio
from backend.app.ai.coach_agent import generate_coach_reply
from backend.app.ml.model_trainer import train_and_evaluate_models

router = APIRouter(prefix="/ai", tags=["AI & Coach"])

@router.post("/text-analysis", response_model=List[AIThemeOut])
def analyze_text(payload: Dict[str, str] = Body(...)):
    text = payload.get("text", "")
    themes = analyze_reflection_text(text)
    return [AIThemeOut(**t) for t in themes]

@router.post("/speech-analysis", response_model=SpeechAnalysisOut)
def analyze_speech(payload: Dict[str, Any] = Body(...)):
    duration = float(payload.get("duration", 65.0))
    res = analyze_speech_audio(duration_seconds=duration)
    return SpeechAnalysisOut(**res)

@router.post("/coach", response_model=CoachResponse)
def talk_to_speaking_coach(
    query: CoachQuery,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Retrieve user's dominant root cause and assessment profile if available
    latest_assessment = db.query(Assessment).filter(
        Assessment.student_id == current_user.id
    ).order_by(Assessment.assessment_date.desc()).first()
    
    top_factor = "Fear of Negative Evaluation"
    student_profile = {
        "name": getattr(current_user, "name", "there") or "there",
        "anxiety_level": "Moderate",
        "top_factors_list": [],
        "speech_data": None
    }

    if latest_assessment:
        student_profile["anxiety_level"] = latest_assessment.anxiety_level or "Moderate"
        factor_scores = db.query(FactorScore).filter(
            FactorScore.assessment_id == latest_assessment.id
        ).order_by(FactorScore.rank.asc()).all()

        if factor_scores:
            top_factor = factor_scores[0].factor_name
            student_profile["top_factors_list"] = [
                (fs.factor_name, int(round(fs.score))) for fs in factor_scores[:3]
            ]
        
        speech = db.query(SpeechAnalysis).filter(
            SpeechAnalysis.assessment_id == latest_assessment.id
        ).first()
        if speech:
            student_profile["speech_data"] = {
                "speech_rate_wpm": speech.speech_rate_wpm,
                "pause_count": speech.pause_count,
                "filler_word_count": speech.filler_word_count,
                "confidence_score": speech.confidence_score
            }

    response_data = generate_coach_reply(
        user_message=query.message,
        top_factor=top_factor,
        student_profile=student_profile,
        conversation_history=query.history
    )
    return CoachResponse(**response_data)

@router.get("/models")
def get_ml_models():
    """
    Returns comparative evaluation metrics across Logistic Regression,
    Random Forest, and Gradient Boosting algorithms on the research benchmark dataset.
    """
    return train_and_evaluate_models()
