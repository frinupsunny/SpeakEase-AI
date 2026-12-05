import json
import datetime
from typing import List, Dict, Any
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.app.database.session import get_db
from backend.app.database.models import (
    User, StudentProfile, Question, Assessment, AssessmentResponse, 
    FactorScore, AIAnalysis, SpeechAnalysis, StudentIntervention,
    AssessmentDraft
)
from backend.app.schemas.all_schemas import (
    QuestionOut, AssessmentSubmit, AssessmentResultOut, FactorScoreOut, 
    ExplanationItem, AIThemeOut, SpeechAnalysisOut, AssessmentDraftSave
)
from backend.app.api.auth_routes import get_current_user
from backend.app.services.questionnaire_data import QUESTIONNAIRE_ITEMS
from backend.app.services.scoring_engine import calculate_statistical_scores
from backend.app.services.speech_service import analyze_speech_audio
from backend.app.ai.root_cause_engine import run_ai_root_cause_fusion
from backend.app.services.intervention_engine import (
    generate_adaptive_cycle_plan,
    evaluate_cycle_progress
)

router = APIRouter(prefix="/assessment", tags=["Assessment"])

def ensure_questions_seeded(db: Session):
    count = db.query(Question).count()
    if count == 0:
        for item in QUESTIONNAIRE_ITEMS:
            q = Question(
                code=item["code"],
                factor=item["factor"],
                question_text=item["question_text"],
                question_type=item["question_type"],
                section=item["section"],
                weight=item.get("weight", 1.0),
                active=True
            )
            db.add(q)
        db.commit()

@router.get("/questions", response_model=List[QuestionOut])
def get_questions(db: Session = Depends(get_db)):
    ensure_questions_seeded(db)
    questions = db.query(Question).filter(Question.active == True).all()
    return questions

@router.get("/draft")
def get_assessment_draft(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    draft = db.query(AssessmentDraft).filter(AssessmentDraft.student_id == current_user.id).first()
    if not draft:
        return {"has_draft": False}
    
    try:
        responses_dict = json.loads(draft.responses_json) if draft.responses_json else {}
    except Exception:
        responses_dict = {}

    return {
        "has_draft": True,
        "current_step": draft.current_step,
        "responses": responses_dict,
        "self_reflection": draft.self_reflection or "",
        "consent_agreed": draft.consent_agreed,
        "updated_at": draft.updated_at.isoformat() if draft.updated_at else None
    }

@router.post("/draft")
def save_assessment_draft(
    draft_in: AssessmentDraftSave,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    draft = db.query(AssessmentDraft).filter(AssessmentDraft.student_id == current_user.id).first()
    
    if not draft:
        draft = AssessmentDraft(
            student_id=current_user.id,
            current_step=draft_in.current_step,
            responses_json=json.dumps(draft_in.responses),
            self_reflection=draft_in.self_reflection or "",
            consent_agreed=draft_in.consent_agreed,
            updated_at=datetime.datetime.utcnow()
        )
        db.add(draft)
    else:
        # Merge responses so existing saved answers are not overwritten or lost
        try:
            existing = json.loads(draft.responses_json) if draft.responses_json else {}
        except Exception:
            existing = {}
        
        for k, v in draft_in.responses.items():
            existing[str(k)] = v
        
        draft.current_step = draft_in.current_step
        draft.responses_json = json.dumps(existing)
        if draft_in.self_reflection is not None:
            draft.self_reflection = draft_in.self_reflection
        draft.consent_agreed = draft_in.consent_agreed
        draft.updated_at = datetime.datetime.utcnow()

    db.commit()
    db.refresh(draft)

    # Sync consent
    if draft_in.consent_agreed:
        profile = db.query(StudentProfile).filter(StudentProfile.user_id == current_user.id).first()
        if not profile:
            profile = StudentProfile(user_id=current_user.id, consent_given=True, consent_date=datetime.datetime.utcnow())
            db.add(profile)
        else:
            profile.consent_given = True
            if not profile.consent_date:
                profile.consent_date = datetime.datetime.utcnow()
        db.commit()

    try:
        final_saved = json.loads(draft.responses_json)
    except Exception:
        final_saved = {}

    return {
        "status": "saved",
        "has_draft": True,
        "current_step": draft.current_step,
        "saved_count": len(final_saved),
        "updated_at": draft.updated_at.isoformat() if draft.updated_at else None
    }

@router.post("/submit", response_model=AssessmentResultOut)
def submit_assessment(
    submit_in: AssessmentSubmit,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    ensure_questions_seeded(db)
    profile = db.query(StudentProfile).filter(StudentProfile.user_id == current_user.id).first()
    
    # Check consent
    if not profile or not profile.consent_given:
        # Auto-record consent if proceeding with submission
        if not profile:
            profile = StudentProfile(user_id=current_user.id)
            db.add(profile)
        profile.consent_given = True
        profile.consent_date = datetime.datetime.utcnow()
        db.commit()

    # Map responses
    all_questions = {q.id: q for q in db.query(Question).filter(Question.active == True).all()}
    responses_by_code: Dict[str, int] = {}
    
    for r in submit_in.responses:
        q = all_questions.get(r.question_id)
        if q:
            responses_by_code[q.code] = r.response_value

    total_required = len(all_questions)
    if len(responses_by_code) < total_required:
        missing_count = total_required - len(responses_by_code)
        raise HTTPException(
            status_code=400, 
            detail=f"All {total_required} questionnaire questions must be answered before final submission. ({missing_count} question(s) remaining)."
        )

    # 1. Rigorous Statistical Calculation
    stat_results = calculate_statistical_scores(
        responses_dict=responses_by_code,
        questions_meta=QUESTIONNAIRE_ITEMS
    )

    # 2. Speech Analysis (if submitted or mock activated)
    speech_output = None
    if submit_in.speech_data:
        speech_output = analyze_speech_audio(
            duration_seconds=submit_in.speech_data.get("duration", 65.0),
            audio_filename=submit_in.speech_data.get("filename", "recording.wav")
        )

    # 3. AI / ML Root-Cause Fusion Layer
    profile_dict = {
        "year_of_study": profile.year_of_study if profile else "Year 3",
        "previous_experience": profile.previous_experience if profile else "Moderate",
        "presentation_frequency": profile.presentation_frequency if profile else "1-2 times per semester"
    }
    
    ai_fusion = run_ai_root_cause_fusion(
        statistical_results=stat_results,
        student_profile=profile_dict,
        self_reflection=submit_in.self_reflection or "",
        speech_data=speech_output
    )

    # 5. Persist to Database
    now = datetime.datetime.utcnow()
    assessment = Assessment(
        student_id=current_user.id,
        participant_id=current_user.participant_id,
        assessment_type=submit_in.assessment_type or "initial",
        assessment_date=now,
        anxiety_score=stat_results["anxiety_score"],
        anxiety_level=stat_results["anxiety_level"],
        stat_mean=stat_results["stat_mean"],
        stat_std=stat_results["stat_std"],
        stat_median=stat_results["stat_median"],
        self_reflection=submit_in.self_reflection,
        has_speech_analysis=speech_output is not None,
        is_demo_data=False,
        created_at=now
    )
    db.add(assessment)
    db.commit()
    db.refresh(assessment)

    # Save individual responses
    for r in submit_in.responses:
        ar = AssessmentResponse(
            assessment_id=assessment.id,
            question_id=r.question_id,
            response_value=r.response_value
        )
        db.add(ar)

    # Save factor scores
    for item in stat_results["factor_scores"]:
        fs = FactorScore(
            assessment_id=assessment.id,
            factor_name=item["factor_name"],
            score=item["score"],
            rank=item["rank"]
        )
        db.add(fs)

    # Save AI analysis
    ai_record = AIAnalysis(
        assessment_id=assessment.id,
        model_name=ai_fusion["model_name"],
        prediction=ai_fusion["predicted_anxiety_level"],
        confidence=ai_fusion["ai_confidence"],
        top_factors_json=json.dumps(ai_fusion["top_3_factors"]),
        explanation_json=json.dumps(ai_fusion["explainable_ai"]),
        nlp_themes_json=json.dumps(ai_fusion["nlp_themes"]),
        recommendation_summary=ai_fusion["ai_interpretation"],
        created_at=now
    )
    db.add(ai_record)

    # Save Speech Analysis if present
    if speech_output:
        sa_record = SpeechAnalysis(
            assessment_id=assessment.id,
            duration_seconds=speech_output["duration_seconds"],
            speech_rate_wpm=speech_output["speech_rate_wpm"],
            pause_count=speech_output["pause_count"],
            filler_word_count=speech_output["filler_word_count"],
            confidence_score=speech_output["confidence_score"],
            pitch_variation_hz=speech_output["pitch_variation_hz"],
            hesitation_index=speech_output["hesitation_index"],
            analysis_result_json=json.dumps(speech_output),
            created_at=now
        )
        db.add(sa_record)

    # 4. Generate Adaptive Multi-Cycle Intervention Plan
    existing_interventions = db.query(StudentIntervention).filter(
        StudentIntervention.student_id == current_user.id
    ).order_by(StudentIntervention.cycle_number.desc()).all()

    previous_assessments = db.query(Assessment).filter(
        Assessment.student_id == current_user.id,
        Assessment.id != assessment.id
    ).order_by(Assessment.assessment_date.asc()).all()

    cycle_number = 1
    eval_data = None
    if existing_interventions and previous_assessments:
        last_int = existing_interventions[0]
        # Advance cycle if previous plan was completed or past 60%
        if last_int.status == "completed" or last_int.completion_percentage >= 60.0:
            cycle_number = (last_int.cycle_number or 1) + 1
        
        # Compare with baseline initial assessment
        initial_assessment = previous_assessments[0]
        initial_factors = db.query(FactorScore).filter(FactorScore.assessment_id == initial_assessment.id).all()
        current_factors = db.query(FactorScore).filter(FactorScore.assessment_id == assessment.id).all()
        eval_data = evaluate_cycle_progress(
            initial_assessment, assessment, initial_factors, current_factors
        )

    # Mark existing active interventions as completed
    for ei in existing_interventions:
        if ei.status == "in_progress":
            ei.status = "completed"
            if not ei.completed_at:
                ei.completed_at = now

    intervention_plan = generate_adaptive_cycle_plan(
        top_factors=ai_fusion["top_3_factors"],
        cycle_number=cycle_number,
        evaluation_data=eval_data
    )

    student_intervention = StudentIntervention(
        student_id=current_user.id,
        assessment_id=assessment.id,
        cycle_number=cycle_number,
        difficulty_level=intervention_plan.get("difficulty_level", "Foundation (Tier 1)"),
        plan_title=intervention_plan["plan_title"],
        plan_json=json.dumps(intervention_plan),
        status="in_progress",
        completion_percentage=0.0,
        started_at=now
    )
    db.add(student_intervention)
    db.add(student_intervention)

    # Clear draft upon final submission
    existing_draft = db.query(AssessmentDraft).filter(AssessmentDraft.student_id == current_user.id).first()
    if existing_draft:
        db.delete(existing_draft)

    db.commit()

    # Format return schema
    return _build_assessment_result_out(assessment, stat_results, ai_fusion, speech_output, intervention_plan)

def _build_assessment_result_out(
    assessment: Assessment,
    stat_results: Dict[str, Any],
    ai_fusion: Dict[str, Any],
    speech_output: Dict[str, Any] = None,
    intervention_plan: Dict[str, Any] = None
) -> AssessmentResultOut:
    return AssessmentResultOut(
        assessment_id=assessment.id,
        participant_id=assessment.participant_id,
        assessment_type=assessment.assessment_type,
        assessment_date=assessment.assessment_date,
        anxiety_score=stat_results["anxiety_score"],
        anxiety_level=stat_results["anxiety_level"],
        stat_mean=stat_results["stat_mean"],
        stat_std=stat_results["stat_std"],
        stat_median=stat_results["stat_median"],
        factor_scores=[FactorScoreOut(**f) for f in stat_results["factor_scores"]],
        ai_predicted_level=ai_fusion["predicted_anxiety_level"],
        ai_confidence=ai_fusion["ai_confidence"],
        top_3_root_causes=[FactorScoreOut(**f) for f in ai_fusion["top_3_factors"]],
        ai_interpretation=ai_fusion["ai_interpretation"],
        explainable_ai=[ExplanationItem(**e) for e in ai_fusion["explainable_ai"]],
        nlp_themes=[AIThemeOut(**t) for t in ai_fusion["nlp_themes"]],
        speech_analysis=SpeechAnalysisOut(**speech_output) if speech_output else None,
        recommended_interventions=intervention_plan.get("recommended_interventions", []) if intervention_plan else [],
        personalized_plan_preview=intervention_plan.get("days", [])[:3] if intervention_plan else [],
        is_demo_data=assessment.is_demo_data
    )

@router.get("/latest", response_model=AssessmentResultOut)
def get_latest_assessment(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    assessment = db.query(Assessment).filter(
        Assessment.student_id == current_user.id
    ).order_by(Assessment.assessment_date.desc()).first()
    
    if not assessment:
        raise HTTPException(status_code=404, detail="No assessments found for this user.")
        
    return _hydrate_assessment_result(assessment, db)

@router.get("/{assessment_id}", response_model=AssessmentResultOut)
def get_assessment_by_id(
    assessment_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    assessment = db.query(Assessment).filter(
        Assessment.id == assessment_id,
        Assessment.student_id == current_user.id
    ).first()
    
    if not assessment:
        raise HTTPException(status_code=404, detail="Assessment not found.")
        
    return _hydrate_assessment_result(assessment, db)

def _hydrate_assessment_result(assessment: Assessment, db: Session) -> AssessmentResultOut:
    factors = db.query(FactorScore).filter(FactorScore.assessment_id == assessment.id).order_by(FactorScore.rank.asc()).all()
    ai_record = db.query(AIAnalysis).filter(AIAnalysis.assessment_id == assessment.id).first()
    speech_record = db.query(SpeechAnalysis).filter(SpeechAnalysis.assessment_id == assessment.id).first()
    intervention = db.query(StudentIntervention).filter(StudentIntervention.assessment_id == assessment.id).first()
    
    factor_list = [{"factor_name": f.factor_name, "score": f.score, "rank": f.rank} for f in factors]
    
    top_3 = []
    explainable = []
    nlp_themes = []
    if ai_record:
        try:
            top_3 = json.loads(ai_record.top_factors_json)
            explainable = json.loads(ai_record.explanation_json)
            if ai_record.nlp_themes_json:
                nlp_themes = json.loads(ai_record.nlp_themes_json)
        except Exception:
            pass

    if not explainable and factor_list:
        from backend.app.ai.explainable_ai import generate_explainable_insights
        explainable = generate_explainable_insights(
            top_factors=top_3 or factor_list[:3],
            nlp_themes=nlp_themes,
            student_profile={"year_of_study": "Year 3", "previous_experience": "Moderate"}
        )

    speech_out = None
    if speech_record:
        try:
            speech_out = json.loads(speech_record.analysis_result_json)
        except Exception:
            pass

    plan_days = []
    recommended = []
    if intervention:
        try:
            p_data = json.loads(intervention.plan_json)
            plan_days = p_data.get("days", [])[:3]
            recommended = p_data.get("recommended_interventions", [])
        except Exception:
            pass

    return AssessmentResultOut(
        assessment_id=assessment.id,
        participant_id=assessment.participant_id,
        assessment_type=assessment.assessment_type,
        assessment_date=assessment.assessment_date,
        anxiety_score=assessment.anxiety_score,
        anxiety_level=assessment.anxiety_level,
        stat_mean=assessment.stat_mean or 50.0,
        stat_std=assessment.stat_std or 12.0,
        stat_median=assessment.stat_median or 50.0,
        factor_scores=[FactorScoreOut(**f) for f in factor_list],
        ai_predicted_level=ai_record.prediction if ai_record else assessment.anxiety_level,
        ai_confidence=ai_record.confidence if ai_record else 0.85,
        top_3_root_causes=[FactorScoreOut(**f) for f in (top_3 or factor_list[:3])],
        ai_interpretation=ai_record.recommendation_summary if ai_record else "Analysis completed.",
        explainable_ai=[ExplanationItem(**e) for e in explainable],
        nlp_themes=[AIThemeOut(**t) for t in nlp_themes],
        speech_analysis=SpeechAnalysisOut(**speech_out) if speech_out else None,
        recommended_interventions=recommended,
        personalized_plan_preview=plan_days,
        is_demo_data=assessment.is_demo_data
    )

@router.get("/history/list")
def get_assessment_history(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    assessments = db.query(Assessment).filter(
        Assessment.student_id == current_user.id
    ).order_by(Assessment.assessment_date.asc()).all()
    
    history = []
    for a in assessments:
        history.append({
            "id": a.id,
            "type": a.assessment_type,
            "date": a.assessment_date.strftime("%Y-%m-%d"),
            "score": a.anxiety_score,
            "level": a.anxiety_level,
            "is_demo_data": a.is_demo_data
        })
    return history
