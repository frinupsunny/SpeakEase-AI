# System Architecture Document

## Project: AI-Driven Identification of Root Causes of Public Speaking Anxiety among Students for Personalized Intervention

### 1. High-Level Architecture Overview

The platform uses a decoupled client-server architecture built for high performance, maintainability, and academic research rigor.

```text
+-------------------------------------------------------------+
|                      Client Layer                           |
|  - React 18 + TypeScript + Vite 8                          |
|  - Tailwind CSS + Lucide Icons + Recharts                  |
|  - Mobile Bottom Navigation + Desktop Sidebar               |
+------------------------------+------------------------------+
                               | HTTPS / JSON (JWT Auth)
                               v
+-------------------------------------------------------------+
|                      API Gateway                            |
|  - FastAPI (Python 3.10+)                                   |
|  - CORS Middleware & Global Error Handlers                  |
|  - Pydantic v2 Input/Output Validation                      |
+------------------------------+------------------------------+
                               |
       +-----------------------+-----------------------+
       |                       |                       |
       v                       v                       v
+---------------+      +----------------+      +---------------+
| Statistical   |      | Multi-Modal AI |      | Personalized  |
| Psychometrics |      | Fusion Layer   |      | Intervention  |
| - Likert Mean |      | - NLP Themes   |      | - 7-Day Plan  |
| - Std Dev     |      | - Prosody Feats|      | - Practice Lab|
| - Median      |      | - Explainability|     | - AI Coach    |
+---------------+      +----------------+      +---------------+
       |                       |                       |
       +-----------------------+-----------------------+
                               |
                               v
+-------------------------------------------------------------+
|                      Persistence Layer                      |
|  - SQLAlchemy 2.0 ORM Engine                                |
|  - SQLite (Local Development) / PostgreSQL (Production)     |
|  - Anonymized Participant Identifier Partitioning           |
+-------------------------------------------------------------+
```

### 2. Module Breakdown

#### Frontend (`/frontend`)
- **`src/pages/LandingPage.tsx`**: Public academic landing portal with research overview, 6-stage methodology diagram, feature highlights, and 1-click demo logins.
- **`src/pages/AuthPage.tsx`**: Dual login/registration page with anonymous ID toggling and instant demo access.
- **`src/pages/StudentDashboard.tsx`**: Personal student hub showing current anxiety status, research prototype score, dominant factor, longitudinal score chart, and active 7-day plan.
- **`src/pages/AssessmentPage.tsx`**: Multi-step questionnaire with research consent gate, 38 Likert questions, self-reflection NLP box with real-time feedback, and speech recorder simulator.
- **`src/pages/AssessmentResultPage.tsx`**: Results display showing score gauges, 8-factor bar breakdown, podium root-cause cards, and Explainable AI rationales.
- **`src/pages/InterventionPlanPage.tsx`**: Interactive 7-day schedule with progress percentages and instant completion state toggles.
- **`src/pages/PracticeModulePage.tsx`**: Communication lab with digital timers, 4-7-8 breathing visualizer, impromptu random topic generator, and practice history logger.
- **`src/pages/SpeakingCoachPage.tsx`**: Interactive conversational AI coach customized to the student's root causes.
- **`src/pages/ProgressTrackingPage.tsx`**: Longitudinal evaluation tracking Pre vs Post intervention changes via line and radar charts.
- **`src/pages/ResearcherDashboardPage.tsx`**: Anonymized institutional dashboard with 7 charts, AI research insights, ML model benchmarks, and CSV export.

#### Backend (`/backend/app`)
- **`config.py`**: Centralized configuration for database connection strings, JWT signing keys, and research score thresholds.
- **`database/session.py` & `database/models.py`**: Relational models for users, student profiles, questions, responses, factor scores, AI analysis, speech metrics, interventions, and practice sessions.
- **`services/scoring_engine.py`**: Pure statistical engine calculating mean, median, standard deviation, and normalized 0–100 anxiety scores.
- **`ai/nlp_analyzer.py`**: Lexical and semantic thematic extractor for qualitative student self-reflections.
- **`ai/root_cause_engine.py`**: Multi-modal fusion layer synthesizing statistical factor scores, demographics, NLP themes, and speech prosody.
- **`ai/explainable_ai.py`**: Explainability generator articulating transparent, evidence-based reasoning for every identified root cause.
- **`services/intervention_engine.py`**: Dynamic 7-day plan generator tailoring tasks to top root causes.
- **`ml/synthetic_data_generator.py` & `ml/model_trainer.py`**: Synthetic cohort generator (n=120) and scikit-learn classification benchmark pipeline.
- **`analytics/research_stats.py`**: Aggregates cohort distributions, cross-tabulations by academic year and presentation experience, Pearson correlation matrix, and CSV export.

---

### 3. REST API Specifications

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/auth/register` | Register new student with optional anonymous participant ID |
| `POST` | `/api/auth/login` | Authenticate user and issue JWT bearer token |
| `GET` | `/api/auth/me` | Fetch authenticated user context |
| `GET` | `/api/student/profile` | Retrieve student demographic and behavioral context |
| `PUT` | `/api/student/profile` | Update student profile variables |
| `POST` | `/api/student/consent` | Record informed research consent timestamp |
| `GET` | `/api/assessment/questions` | Fetch 38 standardized research questionnaire items |
| `POST` | `/api/assessment/submit` | Submit questionnaire, calculate scores, run AI fusion |
| `GET` | `/api/assessment/latest` | Retrieve student's latest assessment result |
| `GET` | `/api/assessment/history/list` | Fetch chronological assessment history |
| `POST` | `/api/ai/text-analysis` | Extract thematic root causes from self-reflection text |
| `POST` | `/api/ai/speech-analysis` | Extract acoustic speech prosody features |
| `POST` | `/api/ai/coach` | Query personalized AI speaking coach |
| `GET` | `/api/ai/models` | Retrieve ML benchmark performance comparisons |
| `GET` | `/api/interventions/current` | Retrieve active 7-day intervention plan |
| `PUT` | `/api/interventions/{id}/toggle-day` | Toggle daily intervention task completion |
| `GET` | `/api/practice/activities` | Fetch communication drill catalog |
| `POST` | `/api/practice/complete` | Record completed practice session |
| `GET` | `/api/progress/summary` | Fetch longitudinal pre vs post progress comparison |
| `GET` | `/api/research/dashboard` | Fetch anonymized cohort analytics and insights |
| `GET` | `/api/research/export` | Download anonymized research dataset as CSV |
| `POST` | `/api/research/retrain-models` | Retrain and benchmark ML classification models |
