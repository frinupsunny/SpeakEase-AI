import json
import datetime
from typing import List, Dict, Any
from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.orm import Session
from backend.app.database.session import get_db
from backend.app.database.models import (
    User, StudentIntervention, PracticeSession, Assessment, FactorScore, AIAnalysis, AssessmentResponse, SpeechAnalysis
)
from backend.app.schemas.all_schemas import (
    PracticeSessionCreate, PracticeSessionOut
)
from backend.app.api.auth_routes import get_current_user
from backend.app.services.intervention_engine import (
    generate_adaptive_cycle_plan,
    evaluate_cycle_progress
)

PRACTICE_ACTIVITIES_LIST = [
    {
        "id": "mirror_practice",
        "name": "Mirror Delivery Practice",
        "category": "Non-Verbal Mastery",
        "duration_seconds": 120,
        "description": "Stand before a mirror and deliver a 2-minute talk focusing on open shoulder posture, natural hand gestures, and smiling at key transition points.",
        "benefits": "Reduces self-consciousness, establishes positive visual self-feedback, and aligns body language."
    },
    {
        "id": "voice_recording",
        "name": "Voice Recording & Playback Review",
        "category": "Speech Analysis",
        "duration_seconds": 90,
        "description": "Record a 90-second voice note explaining an interesting concept. Listen back to observe clarity, pacing, and areas of natural vocal inflection.",
        "benefits": "Desensitizes auditory self-judgment and provides objective feedback on cadence."
    },
    {
        "id": "one_minute_speech",
        "name": "1-Minute Impromptu Sprint",
        "category": "Cognitive Agility",
        "duration_seconds": 60,
        "description": "Pick a spontaneous prompt (e.g. 'My favorite technology', 'A trip I will never forget') and speak continuously for 60 seconds without pausing or apologizing.",
        "benefits": "Builds cognitive resilience against mind-blanks and trains fluid verbal improvisation."
    },
    {
        "id": "breathing_exercise",
        "name": "4-7-8 Parasympathetic Calming",
        "category": "Physiological Regulation",
        "duration_seconds": 180,
        "description": "Follow the guided rhythmic breathing guide: Inhale 4 seconds, gently hold 7 seconds, exhale smoothly 8 seconds. Complete 4 full rounds.",
        "benefits": "Lowers heart rate, reduces cortisol surges, and relieves physical chest/throat tension."
    },
    {
        "id": "eye_contact_practice",
        "name": "Triangle Eye-Contact Simulation",
        "category": "Audience Engagement",
        "duration_seconds": 120,
        "description": "Practice engaging 3 distinct focal points in your room (left corner, center, right corner). Hold each focal point for 4-5 seconds while continuing your speech.",
        "benefits": "Eliminates room-scanning darting eyes and generates a commanding, authentic presence."
    },
    {
        "id": "presentation_practice",
        "name": "5-Minute Full Presentation Run",
        "category": "Rehearsal & Mastery",
        "duration_seconds": 300,
        "description": "Deliver a complete 5-minute presentation from introduction hook to final takeaway using our slide timer pacing.",
        "benefits": "Builds stamina, validates timing buffers, and solidifies presentation confidence."
    }
]

router = APIRouter(tags=["Interventions & Practice"])

def _get_cycle_meta(intervention: StudentIntervention) -> Dict[str, Any]:
    plan_data = json.loads(intervention.plan_json) if intervention.plan_json else {}
    return {
        "id": intervention.id,
        "cycle_number": intervention.cycle_number or plan_data.get("cycle_number", 1),
        "difficulty_level": intervention.difficulty_level or plan_data.get("difficulty_level", "Foundation (Tier 1)"),
        "plan_title": intervention.plan_title,
        "status": intervention.status,
        "completion_percentage": intervention.completion_percentage,
        "started_at": intervention.started_at,
        "completed_at": intervention.completed_at,
        "has_reinforcement": plan_data.get("has_reinforcement", False),
        "stubborn_factors": plan_data.get("stubborn_factors", [])
    }

@router.get("/interventions/current")
def get_current_intervention(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Fetch all cycles for this student
    all_interventions = db.query(StudentIntervention).filter(
        StudentIntervention.student_id == current_user.id
    ).order_by(StudentIntervention.cycle_number.asc(), StudentIntervention.started_at.asc()).all()

    if not all_interventions:
        return {
            "has_plan": False,
            "message": "No active intervention plan. Please complete an assessment to generate your personalized plan."
        }

    # Find the current in_progress plan, or fall back to the latest cycle
    active_plan = next((i for i in reversed(all_interventions) if i.status == "in_progress"), all_interventions[-1])
    plan_data = json.loads(active_plan.plan_json) if active_plan.plan_json else {}

    # Build cycle history list
    available_cycles = [_get_cycle_meta(i) for i in all_interventions]

    return {
        "has_plan": True,
        "id": active_plan.id,
        "cycle_number": active_plan.cycle_number or plan_data.get("cycle_number", 1),
        "difficulty_level": active_plan.difficulty_level or plan_data.get("difficulty_level", "Foundation (Tier 1)"),
        "plan_title": active_plan.plan_title,
        "status": active_plan.status,
        "completion_percentage": active_plan.completion_percentage,
        "started_at": active_plan.started_at,
        "completed_at": active_plan.completed_at,
        "available_cycles": available_cycles,
        "evaluation_summary": plan_data.get("evaluation_summary"),
        "has_reinforcement": plan_data.get("has_reinforcement", False),
        "stubborn_factors": plan_data.get("stubborn_factors", []),
        "reinforcement_drills": plan_data.get("reinforcement_drills", []),
        "plan_details": plan_data
    }

@router.get("/interventions/cycles")
def get_all_cycles(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    interventions = db.query(StudentIntervention).filter(
        StudentIntervention.student_id == current_user.id
    ).order_by(StudentIntervention.cycle_number.asc()).all()

    return [_get_cycle_meta(i) for i in interventions]

@router.get("/interventions/{intervention_id}")
def get_intervention_by_id(
    intervention_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    intervention = db.query(StudentIntervention).filter(
        StudentIntervention.id == intervention_id,
        StudentIntervention.student_id == current_user.id
    ).first()

    if not intervention:
        raise HTTPException(status_code=404, detail="Intervention plan not found")

    plan_data = json.loads(intervention.plan_json) if intervention.plan_json else {}

    # All cycles for quick switching
    all_interventions = db.query(StudentIntervention).filter(
        StudentIntervention.student_id == current_user.id
    ).order_by(StudentIntervention.cycle_number.asc()).all()
    available_cycles = [_get_cycle_meta(i) for i in all_interventions]

    return {
        "has_plan": True,
        "id": intervention.id,
        "cycle_number": intervention.cycle_number or plan_data.get("cycle_number", 1),
        "difficulty_level": intervention.difficulty_level or plan_data.get("difficulty_level", "Foundation (Tier 1)"),
        "plan_title": intervention.plan_title,
        "status": intervention.status,
        "completion_percentage": intervention.completion_percentage,
        "started_at": intervention.started_at,
        "completed_at": intervention.completed_at,
        "available_cycles": available_cycles,
        "evaluation_summary": plan_data.get("evaluation_summary"),
        "has_reinforcement": plan_data.get("has_reinforcement", False),
        "stubborn_factors": plan_data.get("stubborn_factors", []),
        "reinforcement_drills": plan_data.get("reinforcement_drills", []),
        "plan_details": plan_data
    }

@router.put("/interventions/{intervention_id}/toggle-day")
def toggle_day_task(
    intervention_id: int,
    payload: Dict[str, Any] = Body(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    day_number = payload.get("day_number")
    completed = payload.get("completed", True)

    intervention = db.query(StudentIntervention).filter(
        StudentIntervention.id == intervention_id,
        StudentIntervention.student_id == current_user.id
    ).first()

    if not intervention:
        raise HTTPException(status_code=404, detail="Intervention plan not found")

    plan_data = json.loads(intervention.plan_json)
    days = plan_data.get("days", [])
    
    completed_count = 0
    for day in days:
        if day.get("day_number") == day_number:
            day["completed"] = completed
        if day.get("completed", False):
            completed_count += 1

    pct = round((completed_count / len(days)) * 100.0, 1) if days else 0.0
    intervention.completion_percentage = pct
    if pct >= 100.0:
        intervention.status = "completed"
        if not intervention.completed_at:
            intervention.completed_at = datetime.datetime.utcnow()
    else:
        intervention.status = "in_progress"
        intervention.completed_at = None

    intervention.plan_json = json.dumps(plan_data)
    db.commit()

    return {
        "message": "Task status updated",
        "completion_percentage": pct,
        "status": intervention.status,
        "completed_at": intervention.completed_at,
        "days": days
    }

@router.post("/interventions/{intervention_id}/complete-activity")
def complete_daily_activity(
    intervention_id: int,
    payload: Dict[str, Any] = Body(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    day_number = payload.get("day_number")
    activity_type = payload.get("activity_type", "interactive_drill")
    responses = payload.get("responses", {})
    confidence_before = payload.get("confidence_before")
    confidence_after = payload.get("confidence_after")
    reflection = payload.get("reflection", "")
    duration_seconds = payload.get("duration_seconds", 300)

    intervention = db.query(StudentIntervention).filter(
        StudentIntervention.id == intervention_id,
        StudentIntervention.student_id == current_user.id
    ).first()

    if not intervention:
        raise HTTPException(status_code=404, detail="Intervention plan not found")

    plan_data = json.loads(intervention.plan_json)
    days = plan_data.get("days", [])

    now = datetime.datetime.utcnow()
    now_iso = now.strftime("%b %d, %Y at %I:%M %p")
    matched_day = None
    completed_count = 0

    for day in days:
        if day.get("day_number") == day_number:
            day["completed"] = True
            day["completed_at"] = now_iso
            day["activity_data"] = {
                "activity_type": activity_type,
                "responses": responses,
                "confidence_before": confidence_before,
                "confidence_after": confidence_after,
                "reflection": reflection,
                "duration_seconds": duration_seconds,
                "completed_at": now_iso
            }
            matched_day = day
        if day.get("completed", False):
            completed_count += 1

    pct = round((completed_count / len(days)) * 100.0, 1) if days else 0.0
    intervention.completion_percentage = pct
    if pct >= 100.0:
        intervention.status = "completed"
        if not intervention.completed_at:
            intervention.completed_at = now
    else:
        intervention.status = "in_progress"

    intervention.plan_json = json.dumps(plan_data)

    # Save to practice_sessions table for longitudinal tracking
    if matched_day:
        p_session = PracticeSession(
            student_id=current_user.id,
            activity_name=matched_day.get("task", f"Day {day_number} Plan Activity"),
            category=matched_day.get("target_factor", "7-Day Intervention"),
            duration_seconds=duration_seconds,
            completion_status="completed",
            notes=reflection or f"Completed Day {day_number} interactive exercise."
        )
        db.add(p_session)

    db.commit()

    return {
        "message": f"Day {day_number} activity completed and saved successfully!",
        "completion_percentage": pct,
        "status": intervention.status,
        "completed_at": intervention.completed_at,
        "day": matched_day,
        "days": days
    }

@router.post("/interventions/generate-next-cycle")
def generate_next_cycle(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Evaluates latest follow-up assessment against baseline assessment,
    calculates progress & stubborn areas, and generates the next adaptive cycle (Cycle N+1)
    with escalated difficulty and targeted reinforcement drills.
    """
    assessments = db.query(Assessment).filter(
        Assessment.student_id == current_user.id
    ).order_by(Assessment.assessment_date.asc()).all()

    if not assessments:
        raise HTTPException(status_code=400, detail="Cannot generate cycle: No assessments found.")

    initial_assessment = assessments[0]
    latest_assessment = assessments[-1]

    # Factors for initial and latest
    initial_factors = db.query(FactorScore).filter(FactorScore.assessment_id == initial_assessment.id).all()
    latest_factors = db.query(FactorScore).filter(FactorScore.assessment_id == latest_assessment.id).order_by(FactorScore.score.desc()).all()

    # Progress evaluation
    eval_data = evaluate_cycle_progress(
        initial_assessment, latest_assessment, initial_factors, latest_factors
    )

    # Determine next cycle number
    existing_interventions = db.query(StudentIntervention).filter(
        StudentIntervention.student_id == current_user.id
    ).order_by(StudentIntervention.cycle_number.desc()).all()

    current_cycle_num = existing_interventions[0].cycle_number if existing_interventions else 1
    next_cycle_num = current_cycle_num + 1

    # Mark existing active interventions as completed
    for ei in existing_interventions:
        if ei.status == "in_progress":
            ei.status = "completed"
            if not ei.completed_at:
                ei.completed_at = datetime.datetime.utcnow()

    # Prepare top factors format for generator
    top_factors_input = [{"factor_name": f.factor_name, "score": f.score} for f in latest_factors]

    # Generate adaptive plan for next cycle
    new_plan_dict = generate_adaptive_cycle_plan(
        top_factors=top_factors_input,
        cycle_number=next_cycle_num,
        evaluation_data=eval_data
    )

    new_intervention = StudentIntervention(
        student_id=current_user.id,
        assessment_id=latest_assessment.id,
        cycle_number=next_cycle_num,
        difficulty_level=new_plan_dict["difficulty_level"],
        plan_title=new_plan_dict["plan_title"],
        plan_json=json.dumps(new_plan_dict),
        status="in_progress",
        completion_percentage=0.0,
        started_at=datetime.datetime.utcnow()
    )
    db.add(new_intervention)
    db.commit()
    db.refresh(new_intervention)

    return {
        "message": f"Cycle {next_cycle_num} generated successfully!",
        "intervention": _get_cycle_meta(new_intervention),
        "plan_details": new_plan_dict
    }

@router.post("/interventions/seed-demo-cycles")
def seed_demo_cycles(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Seeds a comprehensive multi-cycle demonstration dataset for the current user:
    1. Baseline Assessment (High Anxiety, score: 76.5)
    2. Cycle 1 Plan (Completed 100%, Foundation Tier 1)
    3. Follow-Up Assessment (Moderate Anxiety, score: 51.5, showing progress in confidence but stubborn physiological symptoms)
    4. Cycle 2 Plan (Active in_progress, Application Tier 2, with targeted reinforcement drills for physiological symptoms!)
    """
    now = datetime.datetime.utcnow()
    date_baseline = now - datetime.timedelta(days=7)
    date_cycle1_end = now - datetime.timedelta(days=1)
    date_followup = now

    # 1. Clear any old demo interventions / assessments for this student to ensure a clean, pristine multi-cycle state
    old_assessments = db.query(Assessment).filter(Assessment.student_id == current_user.id).all()
    for oa in old_assessments:
        db.query(FactorScore).filter(FactorScore.assessment_id == oa.id).delete()
        db.query(AIAnalysis).filter(AIAnalysis.assessment_id == oa.id).delete()
        db.query(SpeechAnalysis).filter(SpeechAnalysis.assessment_id == oa.id).delete()
        db.query(AssessmentResponse).filter(AssessmentResponse.assessment_id == oa.id).delete()
    db.query(Assessment).filter(Assessment.student_id == current_user.id).delete()
    db.query(StudentIntervention).filter(StudentIntervention.student_id == current_user.id).delete()
    db.query(PracticeSession).filter(PracticeSession.student_id == current_user.id).delete()
    
    part_id = current_user.participant_id or "PSA-2026-1001"

    # 2. Create Baseline Assessment (Assessment 1)
    base_assessment = Assessment(
        student_id=current_user.id,
        participant_id=part_id,
        assessment_type="initial",
        anxiety_score=76.8,
        anxiety_level="High",
        assessment_date=date_baseline,
        is_demo_data=True
    )
    db.add(base_assessment)
    db.flush()

    base_factors = [
        ("Fear of Negative Evaluation", 86.0, 1),
        ("Low Self-Confidence", 82.0, 2),
        ("Physiological Symptoms", 78.0, 3),
        ("Lack of Preparation", 74.0, 4),
        ("Communication Skills", 70.0, 5),
        ("Social Pressure", 68.0, 6),
        ("Academic Pressure", 64.0, 7),
        ("Previous Negative Experience", 60.0, 8),
    ]
    for fname, score, rank in base_factors:
        db.add(FactorScore(assessment_id=base_assessment.id, factor_name=fname, score=score, rank=rank))

    # 3. Create Cycle 1 Plan (Completed 100%, Tier 1 Foundation)
    cycle1_plan_dict = generate_adaptive_cycle_plan(
        top_factors=[{"factor_name": "Fear of Negative Evaluation"}, {"factor_name": "Low Self-Confidence"}],
        cycle_number=1
    )
    # Mark all 7 days completed for Cycle 1
    for i, day in enumerate(cycle1_plan_dict["days"]):
        day["completed"] = True
        c1_date = (date_baseline + datetime.timedelta(days=i+1)).strftime("%b %d, %Y at %I:%M %p")
        day["completed_at"] = c1_date
        day["activity_data"] = {
            "activity_type": "interactive_drill",
            "confidence_before": 2,
            "confidence_after": 4,
            "reflection": f"Completed Day {i+1} foundation drills successfully.",
            "duration_seconds": 360,
            "completed_at": c1_date
        }

    cycle1_intervention = StudentIntervention(
        student_id=current_user.id,
        assessment_id=base_assessment.id,
        cycle_number=1,
        difficulty_level="Foundation (Tier 1)",
        plan_title=cycle1_plan_dict["plan_title"],
        plan_json=json.dumps(cycle1_plan_dict),
        status="completed",
        completion_percentage=100.0,
        started_at=date_baseline,
        completed_at=date_cycle1_end
    )
    db.add(cycle1_intervention)
    db.flush()

    # 4. Create Follow-Up Assessment (Assessment 2 - showing significant gains in confidence and preparation, but stubborn physiological symptoms)
    followup_assessment = Assessment(
        student_id=current_user.id,
        participant_id=part_id,
        assessment_type="follow-up",
        anxiety_score=52.4,
        anxiety_level="Moderate",
        assessment_date=date_followup,
        is_demo_data=True
    )
    db.add(followup_assessment)
    db.flush()

    followup_factors = [
        ("Physiological Symptoms", 74.0, 1),      # Stubborn: only -4.0 drop!
        ("Fear of Negative Evaluation", 56.0, 2), # Significant: -30.0 drop
        ("Social Pressure", 58.0, 3),             # Moderate: -10.0 drop
        ("Communication Skills", 50.0, 4),        # Moderate: -20.0 drop
        ("Low Self-Confidence", 44.0, 5),         # Significant: -38.0 drop
        ("Lack of Preparation", 42.0, 6),         # Significant: -32.0 drop
        ("Academic Pressure", 48.0, 7),           # Moderate: -16.0 drop
        ("Previous Negative Experience", 40.0, 8) # Significant: -20.0 drop
    ]
    for fname, score, rank in followup_factors:
        db.add(FactorScore(assessment_id=followup_assessment.id, factor_name=fname, score=score, rank=rank))

    # Evaluate progress
    base_factor_objs = db.query(FactorScore).filter(FactorScore.assessment_id == base_assessment.id).all()
    followup_factor_objs = db.query(FactorScore).filter(FactorScore.assessment_id == followup_assessment.id).all()
    eval_data = evaluate_cycle_progress(
        base_assessment, followup_assessment, base_factor_objs, followup_factor_objs
    )

    # 5. Create Cycle 2 Plan (Active in_progress, Tier 2 Application difficulty, with targeted reinforcement for Physiological Symptoms)
    cycle2_plan_dict = generate_adaptive_cycle_plan(
        top_factors=[{"factor_name": "Physiological Symptoms"}, {"factor_name": "Fear of Negative Evaluation"}],
        cycle_number=2,
        evaluation_data=eval_data
    )
    # Mark Day 1 and Day 2 completed to demonstrate active student progress with real interactive results
    d1_time = (date_followup + datetime.timedelta(days=1)).strftime("%b %d, %Y at 10:30 AM")
    cycle2_plan_dict["days"][0]["completed"] = True
    cycle2_plan_dict["days"][0]["completed_at"] = d1_time
    cycle2_plan_dict["days"][0]["activity_data"] = {
        "activity_type": "breathing_chamber",
        "confidence_before": 2,
        "confidence_after": 4,
        "reflection": "The 4-7-8 breathing sequence noticeably lowered my resting heart rate before the trial recording.",
        "duration_seconds": 300,
        "responses": {
            "cycles_completed": 4,
            "technique": "4-7-8 Parasympathetic Vagus Activation"
        },
        "completed_at": d1_time
    }

    d2_time = (date_followup + datetime.timedelta(days=2)).strftime("%b %d, %Y at 11:15 AM")
    cycle2_plan_dict["days"][1]["completed"] = True
    cycle2_plan_dict["days"][1]["completed_at"] = d2_time
    cycle2_plan_dict["days"][1]["activity_data"] = {
        "activity_type": "thought_worksheet",
        "confidence_before": 2,
        "confidence_after": 5,
        "reflection": "Cognitive reframing helped me realize the audience wants useful takeaways, not absolute perfection.",
        "duration_seconds": 420,
        "responses": {
            "negative_thought": "If my voice quivers during the opening slide, everyone will conclude I am incompetent.",
            "reality_check": "Audiences pay attention to the substance of the message. Vocal tremors dissipate quickly once you engage with the material.",
            "balanced_thought": "I will deliver my ideas clearly; small nervous pauses do not invalidate my preparation."
        },
        "completed_at": d2_time
    }

    cycle2_intervention = StudentIntervention(
        student_id=current_user.id,
        assessment_id=followup_assessment.id,
        cycle_number=2,
        difficulty_level="Application & Challenge (Tier 2)",
        plan_title=cycle2_plan_dict["plan_title"],
        plan_json=json.dumps(cycle2_plan_dict),
        status="in_progress",
        completion_percentage=28.6,
        started_at=date_followup,
        completed_at=None
    )
    db.add(cycle2_intervention)

    # 6. Add Practice Sessions for longitudinal practice tracking
    p1 = PracticeSession(
        student_id=current_user.id,
        activity_name="4-7-8 Parasympathetic Vagus Activation",
        category="Physiological Symptoms",
        duration_seconds=300,
        completion_status="completed",
        notes="Heart rate decreased from 104 bpm to 76 bpm prior to trial speech."
    )
    p2 = PracticeSession(
        student_id=current_user.id,
        activity_name="Cognitive Reframing & Reality Testing",
        category="Fear of Negative Evaluation",
        duration_seconds=420,
        completion_status="completed",
        notes="Deconstructed catastrophic assumptions about audience criticism."
    )
    db.add(p1)
    db.add(p2)

    db.commit()

    return {
        "message": "Demo multi-cycle intervention environment initialized successfully!",
        "cycles_seeded": 2,
        "active_cycle": _get_cycle_meta(cycle2_intervention)
    }

@router.get("/practice/activities")
def get_practice_activities():
    return PRACTICE_ACTIVITIES_LIST

@router.post("/practice/complete", response_model=PracticeSessionOut)
def record_practice_session(
    session_in: PracticeSessionCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    session_obj = PracticeSession(
        student_id=current_user.id,
        activity_name=session_in.activity_name,
        category=session_in.category,
        duration_seconds=session_in.duration_seconds,
        completion_status=session_in.completion_status or "completed",
        notes=session_in.notes
    )
    db.add(session_obj)
    db.commit()
    db.refresh(session_obj)
    return session_obj

@router.get("/practice/history", response_model=List[PracticeSessionOut])
def get_practice_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    sessions = db.query(PracticeSession).filter(
        PracticeSession.student_id == current_user.id
    ).order_by(PracticeSession.created_at.desc()).all()
    return sessions
