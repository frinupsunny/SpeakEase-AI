import datetime
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from backend.app.database.session import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(120), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(20), default="student")  # "student"
    participant_id = Column(String(50), unique=True, index=True, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    # Relationships
    profile = relationship("StudentProfile", back_populates="user", uselist=False, cascade="all, delete-orphan")
    assessments = relationship("Assessment", back_populates="user", cascade="all, delete-orphan")
    assessment_draft = relationship("AssessmentDraft", back_populates="user", uselist=False, cascade="all, delete-orphan")
    interventions = relationship("StudentIntervention", back_populates="user", cascade="all, delete-orphan")
    practice_sessions = relationship("PracticeSession", back_populates="user", cascade="all, delete-orphan")

class StudentProfile(Base):
    __tablename__ = "student_profiles"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    age_group = Column(String(20), default="18-22")
    gender = Column(String(30), default="Prefer not to say")
    course = Column(String(100), default="Computer Science & Engineering")
    year_of_study = Column(String(20), default="Year 3")
    institution = Column(String(150), default="University College of Engineering")
    presentation_frequency = Column(String(50), default="1-2 times per semester")
    previous_experience = Column(String(50), default="Moderate")
    env_preference = Column(String(50), default="In-person classroom")
    consent_given = Column(Boolean, default=False)
    consent_date = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    user = relationship("User", back_populates="profile")

class Question(Base):
    __tablename__ = "questions"
    
    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(20), unique=True, index=True)
    factor = Column(String(100), nullable=False, index=True)
    question_text = Column(String(300), nullable=False)
    question_type = Column(String(30), default="likert_5")
    section = Column(String(50), default="root_cause")
    weight = Column(Float, default=1.0)
    active = Column(Boolean, default=True)

class Assessment(Base):
    __tablename__ = "assessments"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    participant_id = Column(String(50), nullable=False, index=True)
    assessment_type = Column(String(30), default="initial")  # "initial" or "followup"
    assessment_date = Column(DateTime, default=datetime.datetime.utcnow)
    
    # Statistical outputs
    anxiety_score = Column(Float, nullable=False)  # Normalized 0 - 100
    anxiety_level = Column(String(30), nullable=False)  # Very Low, Low, Moderate, High, Very High
    stat_mean = Column(Float, nullable=True)
    stat_std = Column(Float, nullable=True)
    stat_median = Column(Float, nullable=True)
    
    # Optional multimodal inputs
    self_reflection = Column(Text, nullable=True)
    has_speech_analysis = Column(Boolean, default=False)
    
    # Label
    is_demo_data = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    user = relationship("User", back_populates="assessments")
    responses = relationship("AssessmentResponse", back_populates="assessment", cascade="all, delete-orphan")
    factor_scores = relationship("FactorScore", back_populates="assessment", cascade="all, delete-orphan")
    ai_analysis = relationship("AIAnalysis", back_populates="assessment", uselist=False, cascade="all, delete-orphan")
    speech_analysis = relationship("SpeechAnalysis", back_populates="assessment", uselist=False, cascade="all, delete-orphan")

class AssessmentResponse(Base):
    __tablename__ = "assessment_responses"
    
    id = Column(Integer, primary_key=True, index=True)
    assessment_id = Column(Integer, ForeignKey("assessments.id"), nullable=False)
    question_id = Column(Integer, ForeignKey("questions.id"), nullable=False)
    response_value = Column(Integer, nullable=False)  # 1 to 5 Likert

    assessment = relationship("Assessment", back_populates="responses")
    question = relationship("Question")

class FactorScore(Base):
    __tablename__ = "factor_scores"
    
    id = Column(Integer, primary_key=True, index=True)
    assessment_id = Column(Integer, ForeignKey("assessments.id"), nullable=False)
    factor_name = Column(String(100), nullable=False)
    score = Column(Float, nullable=False)  # Percentage 0 - 100
    rank = Column(Integer, nullable=False)  # 1 to 8

    assessment = relationship("Assessment", back_populates="factor_scores")

class AIAnalysis(Base):
    __tablename__ = "ai_analyses"
    
    id = Column(Integer, primary_key=True, index=True)
    assessment_id = Column(Integer, ForeignKey("assessments.id"), nullable=False)
    model_name = Column(String(100), default="Explainable AI Root Cause Engine v1.0")
    prediction = Column(String(50), nullable=False)
    confidence = Column(Float, nullable=False)  # 0.0 - 1.0
    top_factors_json = Column(Text, nullable=False)  # JSON string
    explanation_json = Column(Text, nullable=False)  # JSON string
    nlp_themes_json = Column(Text, nullable=True)    # JSON string
    recommendation_summary = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    assessment = relationship("Assessment", back_populates="ai_analysis")

class SpeechAnalysis(Base):
    __tablename__ = "speech_analyses"
    
    id = Column(Integer, primary_key=True, index=True)
    assessment_id = Column(Integer, ForeignKey("assessments.id"), nullable=False)
    duration_seconds = Column(Float, default=60.0)
    speech_rate_wpm = Column(Float, default=135.0)  # words per minute
    pause_count = Column(Integer, default=6)
    filler_word_count = Column(Integer, default=4)
    confidence_score = Column(Float, default=0.78)
    pitch_variation_hz = Column(Float, default=24.5)
    hesitation_index = Column(Float, default=0.35)
    analysis_result_json = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    assessment = relationship("Assessment", back_populates="speech_analysis")

class StudentIntervention(Base):
    __tablename__ = "student_interventions"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    assessment_id = Column(Integer, ForeignKey("assessments.id"), nullable=False)
    cycle_number = Column(Integer, default=1)
    difficulty_level = Column(String(50), default="Foundation (Tier 1)")
    plan_title = Column(String(150), default="7-Day Personalized Speaking Improvement Plan")
    plan_json = Column(Text, nullable=False)  # Detailed 7-day schedule with tasks
    status = Column(String(30), default="in_progress")  # in_progress, completed, superseded
    completion_percentage = Column(Float, default=0.0)
    started_at = Column(DateTime, default=datetime.datetime.utcnow)
    completed_at = Column(DateTime, nullable=True)

    user = relationship("User", back_populates="interventions")

class PracticeSession(Base):
    __tablename__ = "practice_sessions"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    activity_name = Column(String(100), nullable=False)
    category = Column(String(100), default="Gradual Exposure")
    duration_seconds = Column(Integer, default=120)
    completion_status = Column(String(30), default="completed")
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    user = relationship("User", back_populates="practice_sessions")

class AssessmentDraft(Base):
    __tablename__ = "assessment_drafts"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False, index=True)
    current_step = Column(Integer, default=1)
    responses_json = Column(Text, nullable=False, default="{}")  # JSON string of { question_id: response_value }
    self_reflection = Column(Text, nullable=True)
    consent_agreed = Column(Boolean, default=True)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)
    
    user = relationship("User", back_populates="assessment_draft")

