from typing import List, Optional, Dict, Any
from pydantic import BaseModel, EmailStr, Field
import datetime

# --- AUTH SCHEMAS ---
class UserRegister(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(..., min_length=6)
    role: Optional[str] = "student"
    age_group: Optional[str] = "18-22"
    gender: Optional[str] = "Prefer not to say"
    course: Optional[str] = "Computer Science & Engineering"
    year_of_study: Optional[str] = "Year 3"
    institution: Optional[str] = "University College of Engineering"
    use_anonymous_id: Optional[bool] = True

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class PasswordReset(BaseModel):
    email: EmailStr
    new_password: str = Field(..., min_length=6)

class Token(BaseModel):
    access_token: str
    token_type: str
    user_id: int
    name: str
    email: str
    role: str
    participant_id: str

class UserOut(BaseModel):
    id: int
    name: str
    email: str
    role: str
    participant_id: str
    created_at: datetime.datetime

    class Config:
        from_attributes = True

# --- PROFILE SCHEMAS ---
class StudentProfileUpdate(BaseModel):
    age_group: Optional[str] = None
    gender: Optional[str] = None
    course: Optional[str] = None
    year_of_study: Optional[str] = None
    institution: Optional[str] = None
    presentation_frequency: Optional[str] = None
    previous_experience: Optional[str] = None
    env_preference: Optional[str] = None
    consent_given: Optional[bool] = None

class StudentProfileOut(BaseModel):
    id: int
    user_id: int
    age_group: str
    gender: str
    course: str
    year_of_study: str
    institution: str
    presentation_frequency: str
    previous_experience: str
    env_preference: str
    consent_given: bool
    consent_date: Optional[datetime.datetime]

    class Config:
        from_attributes = True

# --- ASSESSMENT SCHEMAS ---
class QuestionOut(BaseModel):
    id: int
    code: str
    factor: str
    question_text: str
    question_type: str
    section: str
    weight: float

    class Config:
        from_attributes = True

class ResponseItem(BaseModel):
    question_id: int
    response_value: int = Field(..., ge=1, le=5)

class AssessmentDraftSave(BaseModel):
    current_step: int = 1
    responses: Dict[int, int] = {}
    self_reflection: Optional[str] = None
    consent_agreed: bool = True

class AssessmentDraftOut(BaseModel):
    has_draft: bool
    current_step: Optional[int] = 1
    responses: Optional[Dict[str, int]] = {}
    self_reflection: Optional[str] = None
    consent_agreed: Optional[bool] = True
    updated_at: Optional[str] = None

class AssessmentSubmit(BaseModel):
    assessment_type: Optional[str] = "initial"  # "initial" | "followup"
    responses: List[ResponseItem]
    self_reflection: Optional[str] = None
    speech_data: Optional[Dict[str, Any]] = None

class FactorScoreOut(BaseModel):
    factor_name: str
    score: float
    rank: int

class AIThemeOut(BaseModel):
    factor: str
    confidence: float
    excerpt: Optional[str] = None

class ExplanationItem(BaseModel):
    factor_name: str
    rank: int
    score_percentage: float
    rationale: str
    key_signals: List[str]

class SpeechAnalysisOut(BaseModel):
    duration_seconds: float
    speech_rate_wpm: float
    pause_count: int
    filler_word_count: int
    confidence_score: float
    hesitation_index: float
    pitch_variation_hz: float
    observations: List[str]
    disclaimer: str

class AssessmentResultOut(BaseModel):
    assessment_id: int
    participant_id: str
    assessment_type: str
    assessment_date: datetime.datetime
    
    # Statistical computation
    anxiety_score: float
    anxiety_level: str
    stat_mean: float
    stat_std: float
    stat_median: float
    
    # Factor breakdown
    factor_scores: List[FactorScoreOut]
    
    # AI/ML Layer
    ai_predicted_level: str
    ai_confidence: float
    top_3_root_causes: List[FactorScoreOut]
    ai_interpretation: str
    explainable_ai: List[ExplanationItem]
    nlp_themes: List[AIThemeOut]
    speech_analysis: Optional[SpeechAnalysisOut] = None
    
    # Recommended Interventions
    recommended_interventions: List[str]
    personalized_plan_preview: List[Dict[str, Any]]
    
    is_demo_data: bool = False

# --- PRACTICE & INTERVENTION SCHEMAS ---
class PracticeSessionCreate(BaseModel):
    activity_name: str
    category: str
    duration_seconds: int
    completion_status: Optional[str] = "completed"
    notes: Optional[str] = None

class PracticeSessionOut(BaseModel):
    id: int
    activity_name: str
    category: str
    duration_seconds: int
    completion_status: str
    notes: Optional[str]
    created_at: datetime.datetime

    class Config:
        from_attributes = True

class InterventionPlanOut(BaseModel):
    id: int
    assessment_id: int
    plan_title: str
    status: str
    completion_percentage: float
    days: List[Dict[str, Any]]

# --- AI COACH SCHEMAS ---
class CoachQuery(BaseModel):
    message: str
    history: Optional[List[Dict[str, Any]]] = None

class CoachResponse(BaseModel):
    reply: str
    relevant_factor: Optional[str] = None
    suggested_activities: List[str]
    disclaimer: str
