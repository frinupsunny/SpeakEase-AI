from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.app.database.session import get_db
from backend.app.database.models import (
    User, Assessment, FactorScore, PracticeSession, StudentIntervention
)
from backend.app.api.auth_routes import get_current_user

router = APIRouter(prefix="/progress", tags=["Progress & Longitudinal Tracking"])

@router.get("/summary")
def get_progress_summary(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    assessments = db.query(Assessment).filter(
        Assessment.student_id == current_user.id
    ).order_by(Assessment.assessment_date.asc()).all()

    if not assessments:
        return {
            "has_data": False,
            "message": "Complete an initial assessment to begin tracking your progress."
        }

    # Score timeline for line chart
    score_timeline = []
    for idx, a in enumerate(assessments, start=1):
        score_timeline.append({
            "assessment_number": f"Assessment {idx}",
            "type": a.assessment_type.capitalize(),
            "date": a.assessment_date.strftime("%b %d, %Y"),
            "anxiety_score": a.anxiety_score,
            "anxiety_level": a.anxiety_level,
            "is_demo_data": a.is_demo_data
        })

    first_assessment = assessments[0]
    latest_assessment = assessments[-1]

    # Factor radar / comparison between first and latest
    first_factors = db.query(FactorScore).filter(
        FactorScore.assessment_id == first_assessment.id
    ).all()
    first_factor_map = {f.factor_name: f.score for f in first_factors}

    latest_factors = db.query(FactorScore).filter(
        FactorScore.assessment_id == latest_assessment.id
    ).all()
    latest_factor_map = {f.factor_name: f.score for f in latest_factors}

    radar_comparison = []
    all_factor_names = [
        "Fear of Negative Evaluation", "Low Self-Confidence", "Previous Negative Experience",
        "Lack of Preparation", "Communication Skills", "Physiological Symptoms",
        "Social Pressure", "Academic Pressure"
    ]
    for fname in all_factor_names:
        radar_comparison.append({
            "factor_name": fname,
            "initial_score": first_factor_map.get(fname, 0.0),
            "latest_score": latest_factor_map.get(fname, first_factor_map.get(fname, 0.0)),
            "delta": round(first_factor_map.get(fname, 0.0) - latest_factor_map.get(fname, first_factor_map.get(fname, 0.0)), 1)
        })

    # Practice stats
    practice_sessions = db.query(PracticeSession).filter(
        PracticeSession.student_id == current_user.id
    ).all()
    total_practice_count = len(practice_sessions)
    total_practice_minutes = round(sum(p.duration_seconds for p in practice_sessions) / 60.0, 1)

    # Interventions info across cycles
    all_interventions = db.query(StudentIntervention).filter(
        StudentIntervention.student_id == current_user.id
    ).order_by(StudentIntervention.cycle_number.asc()).all()

    completed_cycles_count = sum(1 for i in all_interventions if i.status == "completed" or i.completion_percentage >= 100.0)
    active_intervention = next((i for i in reversed(all_interventions) if i.status == "in_progress"), all_interventions[-1] if all_interventions else None)
    active_cycle_number = active_intervention.cycle_number if active_intervention else 1
    intervention_pct = active_intervention.completion_percentage if active_intervention else 0.0

    cycles_summary = [
        {
            "id": i.id,
            "cycle_number": i.cycle_number or 1,
            "difficulty_level": i.difficulty_level or "Foundation (Tier 1)",
            "plan_title": i.plan_title,
            "status": i.status,
            "completion_percentage": i.completion_percentage,
            "started_at": i.started_at.strftime("%b %d, %Y") if i.started_at else None,
            "completed_at": i.completed_at.strftime("%b %d, %Y") if i.completed_at else None
        }
        for i in all_interventions
    ]

    score_change = round(first_assessment.anxiety_score - latest_assessment.anxiety_score, 1)
    
    return {
        "has_data": True,
        "total_assessments": len(assessments),
        "initial_score": first_assessment.anxiety_score,
        "initial_level": first_assessment.anxiety_level,
        "latest_score": latest_assessment.anxiety_score,
        "latest_level": latest_assessment.anxiety_level,
        "score_change": score_change,
        "score_timeline": score_timeline,
        "radar_comparison": radar_comparison,
        "total_practice_count": total_practice_count,
        "total_practice_minutes": total_practice_minutes,
        "completed_cycles_count": completed_cycles_count,
        "active_cycle_number": active_cycle_number,
        "cycles_summary": cycles_summary,
        "intervention_completion_pct": intervention_pct,
        "interpretation": (
            f"Your self-reported public speaking anxiety research prototype score has changed by {score_change:+0.1f} points "
            f"since your initial baseline assessment." if len(assessments) > 1 else
            "Initial baseline recorded. Complete practice activities and follow-up assessment to view progress comparison."
        ),
        "disclaimer": "Scores represent research prototype estimates and do not constitute clinical improvement metrics."
    }
