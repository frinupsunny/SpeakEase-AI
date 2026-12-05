# SpeakEase AI

**AI-Driven Identification of Root Causes of Public Speaking Anxiety Among Students for Personalized Intervention**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110%2B-009688?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-19-61DAFB?style=flat-square&logo=react&logoColor=black)](https://react.dev/)
[![TypeScript](https://img.shields.io/badge/TypeScript-6.0-3178C6?style=flat-square&logo=typescript&logoColor=white)](https://www.typescriptlang.org/)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-4.3-06B6D4?style=flat-square&logo=tailwindcss&logoColor=white)](https://tailwindcss.com/)
[![SQLite](https://img.shields.io/badge/SQLite-SQLAlchemy_2.0-003B57?style=flat-square&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.4%2B-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)

> **Academic & Non-Clinical Disclaimer:** SpeakEase AI is an academic software prototype built for student communication support. It provides *estimated anxiety levels*, *contributing factor analysis*, and *educational practice guidance* — it does **not** perform clinical or medical diagnoses.

---

## 1. Introduction

**SpeakEase AI** is an exclusively student-focused full-stack web application that helps college and university students identify the specific underlying triggers of their public speaking anxiety (glossophobia) and follow an adaptive, structured 7-day improvement program.

Rather than giving generic speaking tips, SpeakEase AI combines structured psychometric scoring, keyword-based Natural Language Processing (NLP) of student self-reflections, exploratory speech-timing metrics, and Explainable AI (XAI) reasoning to pinpoint a student's primary anxiety drivers and tailor exercises accordingly.

---

## 2. Problem Statement

Public speaking anxiety affects a large share of college students during seminars, project defenses, vivas, and classroom presentations. Most self-help resources treat speaking anxiety as a single, uniform problem—offering generic advice like *"just practice more"* or *"take a deep breath."*

In reality, speaking anxiety stems from distinct root causes across different students:
- Cognitive fear of being judged or embarrassed (**Fear of Negative Evaluation**)
- Low belief in one's speaking capability (**Low Self-Confidence**)
- Past embarrassing speaking events (**Previous Negative Experience**)
- Inadequate slide organization or rehearsal (**Lack of Preparation**)
- Pacing, articulation, or delivery gaps (**Communication Skills**)
- Autonomic stress responses like trembling or rapid heartbeat (**Physiological Symptoms**)
- Peer comparison (**Social Pressure**) and grading stakes (**Academic Pressure**)

Without isolating *which* factors drive an individual student's anxiety, practice efforts remain unfocused and improvement is difficult to measure over time.

---

## 3. Project Objectives

1. **Quantify Speaking Anxiety:** Measure overall speaking anxiety (`0–100` normalized score across five severity tiers) using a standardized 38-item Likert questionnaire.
2. **Identify Individual Root Causes:** Rank 8 distinct psychological, behavioral, and academic factors and augment psychometric scores with NLP reflection analysis and speech timing metrics.
3. **Provide Explainable Diagnostics:** Present transparent, human-readable explanations showing *why* each top factor was flagged rather than outputting an opaque score.
4. **Deliver Adaptive 7-Day Interventions:** Generate multi-cycle 7-day action plans with interactive daily activities that escalate in difficulty across cycles (Tier 1 Foundation → Tier 2 Application → Tier 3 Mastery) and reinforce stubborn factors.
5. **Support Self-Paced Practice & Coaching:** Provide a Practice Lab (timers, 4-7-8 breathing pacer, impromptu topic sprints) and an offline, privacy-preserving CBT-based AI Speaking Coach.
6. **Track Longitudinal Progress:** Compare initial baseline vs. follow-up assessments using radar charts and score-reduction timelines.

---

## 4. Key Features

- **Student Authentication & Session Security:**
  - Student registration (`PSA-2026-XXXX` anonymized participant ID assignment), login, and password reset.
  - Salted `bcrypt` password hashing, `HS256` JWT authentication, and persistent HTTP cookies (`access_token`, `speakease_session`) with a strict **2-hour (`7200s`) session timeout** and automatic logout on expiration.
  - Cookie consent banner (`CookieBanner`) informing users about essential session and form cookies.
- **Multi-Modal Diagnostic Assessment:**
  - Informed consent workflow and automatic draft saving (`AssessmentDraft`).
  - **38 validated Likert-scale items** (6 general public speaking experience items + 32 items across 8 root-cause subscales, including reverse-scored items).
  - Optional free-text self-reflection and browser audio recording step.
- **Explainable Root-Cause AI Analysis:**
  - Statistical scoring (`scoring_engine.py`) fused with lexical NLP theme extraction (`nlp_analyzer.py`) and speech prosody metrics (`speech_service.py`).
  - Interactive radar visualization of all 8 factors, AI confidence score, and structured XAI justifications (`explainable_ai.py`).
- **Adaptive 7-Day Intervention Plan & Interactive Daily Activities:**
  - Multi-cycle progression across **Tier 1 (Foundation)**, **Tier 2 (Intermediate Application)**, and **Tier 3 (Advanced Mastery)**.
  - Clicking any day opens `DailyActivityModal` with tailored interactive tasks: **4-7-8 Breathing Chamber**, **Speech Practice Recorder**, **Cognitive Reframing Thought Worksheet**, **Speech Outline Builder**, **Interactive Quiz**, **Video/Delivery Rubric Audit**, and **Pre/Post Confidence Reflection (`1–5`)**.
  - Automatic cycle evaluation comparing follow-up scores against baseline to reinforce stubborn factors in subsequent cycles.
- **Practice Lab:**
  - Self-paced practice modules with countdown timer, random impromptu topic generator, 4-7-8 vagal breathing guide, and practice session logging.
- **Context-Aware AI Speaking Coach:**
  - Conversational interface (`SpeakingCoachPage`) backed by `coach_agent.py`.
  - Automatically reads the logged-in student's dominant anxiety factors and speech profile from SQLite, classifies message intent across 9 categories, maintains conversation context, recommends concrete drills, and appends a non-clinical safety disclaimer.
- **Longitudinal Progress Tracking & Dashboard:**
  - Student home dashboard (`StudentDashboard`) and analytics page (`ProgressTrackingPage`) featuring baseline vs. follow-up factor radar comparisons and score trajectory charts.

---

## 5. Technologies Used and Their Roles

### Frontend
| Technology | Version | Role in Project |
| :--- | :--- | :--- |
| **React** | `^19.2.8` | Component-based Single Page Application (SPA) UI |
| **TypeScript** | `~6.0.2` | Static type safety across pages, components, and API client |
| **Vite** | `^8.3.0` | Fast development server (`:5173`), HMR, `/api` proxy, and production bundler |
| **Tailwind CSS** | `^4.3.3` | Utility-first responsive styling, gradients, and layout system |
| **Recharts** | `^3.10.1` | Interactive Radar charts (8-factor comparison) and Line charts (score timeline) |
| **Lucide React** | `^1.52.0` | Consistent vector UI iconography |
| **React Markdown** | `^10.1.0` | Rich formatting for AI Speaking Coach responses |
| **Oxlint** | `^1.81.0` | Fast frontend linting and React Rules-of-Hooks checks |

### Backend, AI/ML & Database
| Technology | Version | Role in Project |
| :--- | :--- | :--- |
| **Python** | `3.10+` | Core backend runtime |
| **FastAPI** | `>=0.110.0` | High-performance REST API framework with automatic OpenAPI docs (`/docs`) |
| **Uvicorn** | `>=0.28.0` | ASGI server hosting the FastAPI application on port `8000` |
| **Pydantic v2** | `>=2.6.0` | Strict request/response schema validation and serialization |
| **SQLAlchemy** | `>=2.0.0` | Relational ORM mapping 10 SQLite tables |
| **SQLite** | Built-in | Local relational persistence (`anxiety_research.db`) |
| **PyJWT** | `>=2.8.0` | `HS256` JSON Web Token creation and verification (2-hour expiry) |
| **bcrypt / passlib** | `>=4.1.2` | Secure password salting and hashing |
| **scikit-learn** | `>=1.4.0` | Training & benchmarking Logistic Regression, Random Forest, and Gradient Boosting classifiers |
| **NumPy & Pandas** | `>=1.26 / >=2.2` | Psychometric subscale normalization, descriptive statistics (`mean`, `median`, `std`), and ML data handling |

---

## 6. System Architecture and Workflow

### High-Level Architecture

```text
+-------------------------------------------------------------------+
|                   Frontend Client (React 19 + TS)                 |
|     Vite Dev Server (:5173)  |  Tailwind CSS  |  Recharts UI      |
+---------------------------------+---------------------------------+
                                  | REST JSON + Bearer JWT + Cookies
                                  | (Vite proxy: /api -> :8000)
                                  v
+-------------------------------------------------------------------+
|                   FastAPI Backend Server (:8000)                  |
|                                                                   |
|  [Auth & Sessions]    [Assessment API]    [Interventions & Lab]   |
|  [Student Profile]    [AI Coach API]      [Progress Analytics]    |
+----------+----------------------+-------------------+-------------+
           |                      |                   |
           v                      v                   v
+--------------------+  +-------------------+  +--------------------+
| Scoring & Prosody  |  | AI & XAI Layer    |  | Adaptive Engine    |
| - 38-item Likert   |  | - Lexical NLP     |  | - Tier 1/2/3 Plans |
| - 8 Factor Scales  |  | - Factor Fusion   |  | - Stubborn Factor  |
| - WPM & Pauses     |  | - CBT Coach Agent |  |   Reinforcement    |
+--------------------+  +-------------------+  +--------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|               SQLAlchemy ORM  -->  SQLite Database                |
|                     (anxiety_research.db)                         |
+-------------------------------------------------------------------+
```

### End-to-End Student Workflow

```text
1. Landing & Auth ──► Register / Sign In (JWT + 2-Hour Session Cookie)
        │
        ▼
2. Assessment     ──► Informed Consent ─► 38 Likert Items ─► Reflection Text ─► Speech Audio
        │
        ▼
3. AI Root Causes ──► Psychometric Scoring + NLP Themes + Prosody Fusion ─► XAI Radar Report
        │
        ▼
4. 7-Day Plan     ──► Cycle 1 (Tier 1) ─► Interactive Daily Activities (Modal + Reflection)
        │
        ▼
5. Practice & Coach ► Practice Lab (4-7-8 Breathing / Sprints) + CBT AI Speaking Coach Chat
        │
        ▼
6. Progress Loop  ──► Follow-Up Assessment ─► Baseline Comparison ─► Adaptive Cycle 2+ Plan
```

---

## 7. Project Folder Structure

```text
SpeakEase-AI/
├── .env.example                           # Sample environment variables
├── .gitignore                             # Excludes venv, node_modules, .db, dist, logs
├── README.md                              # Project documentation
├── docker-compose.yml                     # Docker services setup reference
├── start_servers.bat                      # Windows script to launch backend & frontend
├── test_system.py                         # 14-step automated integration & ML test suite
│
├── docs/                                  # Technical design documentation
│   ├── ai-methodology.md
│   ├── architecture.md
│   └── database.md
│
├── backend/
│   ├── requirements.txt                   # Python package dependencies
│   └── app/
│       ├── config.py                      # App settings, CORS, JWT secret & 120-min expiry
│       ├── main.py                        # FastAPI entry point, migrations, seeding, routers
│       ├── ai/
│       │   ├── coach_agent.py             # Offline CBT intent router & drill catalog
│       │   ├── explainable_ai.py          # Human-readable clinical reasoning generator
│       │   ├── nlp_analyzer.py            # Regex/lexicon thematic analyzer for reflections
│       │   └── root_cause_engine.py       # Multi-modal fusion classifier
│       ├── api/
│       │   ├── ai_routes.py               # /api/ai/* (coach, text/speech analysis, models)
│       │   ├── assessment_routes.py       # /api/assessment/* (questions, drafts, submit)
│       │   ├── auth_routes.py             # /api/auth/* (register, login, logout, session)
│       │   ├── intervention_routes.py     # /api/interventions/* & /api/practice/*
│       │   ├── progress_routes.py         # /api/progress/summary
│       │   └── student_routes.py          # /api/student/* (profile & consent)
│       ├── database/
│       │   ├── models.py                  # 10 SQLAlchemy ORM tables
│       │   └── session.py                 # SQLite engine & get_db session provider
│       ├── ml/
│       │   ├── model_trainer.py           # Logistic Regression, Random Forest, Grad. Boosting
│       │   └── synthetic_data_generator.py# Synthetic student benchmark dataset generator
│       ├── schemas/
│       │   ├── __init__.py
│       │   └── all_schemas.py             # Pydantic v2 input/output models
│       └── services/
│           ├── auth_service.py            # bcrypt hashing & PyJWT encode/decode
│           ├── intervention_engine.py     # Tier 1-3 catalogs & adaptive progression logic
│           ├── questionnaire_data.py      # 38 standardized assessment questions
│           ├── scoring_engine.py          # Normalized scoring & 8 factor rankings
│           └── speech_service.py          # Prototype acoustic prosody analyzer
│
└── frontend/
    ├── index.html                         # HTML shell
    ├── package.json                       # Frontend dependencies & npm scripts
    ├── tailwind.config.js                 # Tailwind configuration
    ├── tsconfig.json                      # TypeScript project configuration
    ├── vite.config.ts                     # Vite dev server & /api proxy configuration
    ├── public/
    │   └── favicon.svg                    # App icon
    └── src/
        ├── main.tsx                       # React DOM bootstrap
        ├── App.tsx                        # State-based routing, 2h timeout monitor, layout
        ├── index.css                      # Tailwind imports & custom glass-card styles
        ├── assets/
        │   ├── speakease-hero-left.png
        │   └── speakease-hero-right.png
        ├── components/
        │   ├── CookieBanner.tsx           # Bottom cookie consent notice
        │   ├── DailyActivityModal.tsx     # Guided interactive daily exercise modal
        │   ├── MobileBottomNav.tsx        # Mobile navigation bar
        │   ├── Navbar.tsx                 # Top bar & auth menu
        │   └── Sidebar.tsx                # Desktop student navigation sidebar
        ├── pages/
        │   ├── AssessmentPage.tsx         # 38-item questionnaire, draft save & audio recorder
        │   ├── AssessmentResultPage.tsx   # Root-cause radar, NLP themes & XAI arguments
        │   ├── AuthPage.tsx               # Sign In, Student Registration & Password Reset
        │   ├── InterventionPlanPage.tsx   # Multi-cycle 7-day interactive plan
        │   ├── LandingPage.tsx            # Public landing page
        │   ├── PracticeModulePage.tsx     # Practice Lab (breathing, topic sprint, timer)
        │   ├── ProfilePage.tsx            # Student profile & consent view
        │   ├── ProgressTrackingPage.tsx   # Longitudinal comparison charts
        │   ├── SpeakingCoachPage.tsx      # Conversational CBT AI Speaking Coach
        │   └── StudentDashboard.tsx       # Student overview & score trajectory
        └── services/
            └── api.ts                     # Typed fetch wrapper, token/cookie & 2h TTL logic
```

---

## 8. Installation and Setup Instructions

### Prerequisites
- **Python 3.10+**
- **Node.js 18+** and **npm**
- **Git**

### 1. Clone the Repository
```bash
git clone https://github.com/frinupsunny/SpeakEase-AI.git
cd SpeakEase-AI
```

### 2. Configure Environment (Optional)
A default configuration works out of the box using SQLite (`anxiety_research.db`). To customize secrets or database URLs, copy `.env.example` to `.env`:
```bash
cp .env.example .env
```

### 3. Install Backend Dependencies
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
# source venv/bin/activate

pip install -r backend/requirements.txt
```

### 4. Install Frontend Dependencies
```bash
cd frontend
npm install
cd ..
```

---

## 9. Frontend and Backend Execution Commands

### Option A: Run Manually in Two Terminals

**Terminal 1 — Start FastAPI Backend (`http://127.0.0.1:8000`):**
```bash
python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload
```
- Interactive Swagger API Docs: `http://127.0.0.1:8000/docs`
- Health Check Endpoint: `http://127.0.0.1:8000/api/health`

**Terminal 2 — Start React Vite Frontend (`http://localhost:5173`):**
```bash
npm run dev --prefix frontend
```

### Option B: Windows Quick Launcher
Run the batch script from the repository root:
```cmd
start_servers.bat
```

### Run Automated Integration & ML Tests
With the backend server running on port `8000`:
```bash
python test_system.py
```

### Frontend Production Build & Lint
```bash
npm run build --prefix frontend
npm run lint --prefix frontend
```

---

## 10. API Information

All API routes are mounted under the `/api` prefix in `backend/app/main.py`. Interactive OpenAPI documentation is available at `http://127.0.0.1:8000/docs`.

| Module | Method & Endpoint | Description |
| :--- | :--- | :--- |
| **System** | `GET /api/health` | Health check and database connectivity status |
| **Auth** | `POST /api/auth/register` | Register a student account, assign `PSA-2026-XXXX`, issue 2h JWT & cookies |
| | `POST /api/auth/login` | Authenticate student and set 2-hour session cookies (`access_token`, `speakease_session`) |
| | `POST /api/auth/logout` | Clear session and authentication cookies |
| | `GET /api/auth/session` | Inspect active session metadata and detected cookies |
| | `GET /api/auth/me` | Return current authenticated student profile |
| | `POST /api/auth/reset-password` | Reset registered student password |
| **Student** | `GET /api/student/profile` | Retrieve student academic profile and consent status |
| | `PUT /api/student/profile` | Update college, year of study, experience, and environment preference |
| | `POST /api/student/consent` | Record informed assessment consent timestamp |
| **Assessment** | `GET /api/assessment/questions` | Fetch the 38 active standardized Likert questions |
| | `GET /api/assessment/draft` | Load autosaved in-progress assessment responses |
| | `POST /api/assessment/draft` | Save partial responses and current step |
| | `POST /api/assessment/submit` | Score assessment, run NLP + XAI fusion, generate Cycle 1 plan |
| | `GET /api/assessment/latest` | Fetch latest assessment result, 8 factor scores, and XAI data |
| | `GET /api/assessment/{id}` | Retrieve specific historical assessment result |
| | `GET /api/assessment/history/list` | List all completed assessments chronologically |
| **Interventions** | `GET /api/interventions/current` | Get active 7-day intervention plan |
| | `GET /api/interventions/cycles` | List all intervention cycles (Cycle 1, Cycle 2, etc.) |
| | `GET /api/interventions/{id}` | Fetch details of a specific intervention cycle |
| | `PUT /api/interventions/{id}/toggle-day` | Toggle completion status for a given day |
| | `POST /api/interventions/{id}/complete-activity` | Save interactive modal responses, confidence ratings (`1–5`), and reflection |
| | `POST /api/interventions/generate-next-cycle` | Evaluate baseline vs. follow-up and synthesize the next cycle tier |
| **Practice Lab** | `GET /api/practice/activities` | List available guided practice drills |
| | `POST /api/practice/complete` | Log completed practice session |
| | `GET /api/practice/history` | Retrieve student's practice history |
| **AI & ML** | `POST /api/ai/coach` | Send query & conversation history to the personalized CBT Speaking Coach |
| | `POST /api/ai/text-analysis` | Extract thematic NLP cues from reflection text |
| | `POST /api/ai/speech-analysis` | Generate speech prosody observation metrics |
| | `GET /api/ai/models` | Benchmark Logistic Regression, Random Forest, and Gradient Boosting |
| **Progress** | `GET /api/progress/summary` | Retrieve baseline vs. latest scores, reduction delta, and radar comparison |

---

## 11. Screenshots

> *Add captured screenshots of your running application to a `screenshots/` folder and update the paths below.*

| Landing Page | Student Dashboard |
| :---: | :---: |
| ![Landing Page](screenshots/landing-page.png) | ![Student Dashboard](screenshots/student-dashboard.png) |
| *Public hero introduction & privacy consent banner* | *Anxiety trajectory, metrics & active 7-day summary* |

| Multi-Modal Assessment | AI Root-Cause Diagnostics (XAI) |
| :---: | :---: |
| ![Assessment](screenshots/assessment-page.png) | ![AI Results](screenshots/ai-results.png) |
| *38-item questionnaire, reflection & audio step* | *8-factor radar chart, NLP cues & XAI reasoning* |

| Interactive 7-Day Plan | AI Speaking Coach & Progress Tracking |
| :---: | :---: |
| ![7-Day Plan](screenshots/intervention-plan.png) | ![Speaking Coach](screenshots/ai-coach.png) |
| *Tiered multi-cycle schedule & guided activity modal* | *Context-aware CBT guidance & longitudinal charts* |

---

## 12. Current Implementation and Limitations

To keep documentation transparent for developers and academic evaluators, the following prototype boundaries apply in the current codebase:

- **Synthetic ML Training Data:** The supervised classification models in `backend/app/ml/model_trainer.py` (Logistic Regression, Random Forest, Gradient Boosting) are benchmarked on a **synthetic dataset (`n = 200`)** produced by `synthetic_data_generator.py` (`backend/app/ml/`), rather than real longitudinal university clinical records.
- **Simulated Acoustic Speech Metrics:** While the frontend captures real microphone audio (`MediaRecorder`), `backend/app/services/speech_service.py` currently computes realistic exploratory acoustic estimates from recording duration rather than running server-side ASR/DSP inference (such as Whisper or Praat).
- **Rule-Based AI Coach & Lexical NLP:** Both `coach_agent.py` and `nlp_analyzer.py` operate offline using curated CBT protocols, semantic keyword dictionaries, and intent rules rather than an external cloud LLM or transformer embedding model. This preserves student privacy and zero API cost, but limits open-ended conversational flexibility outside predefined intents.
- **Seeded Startup Data:** On startup, `backend/app/main.py` seeds the 38 questionnaire items, creates a default student account (`student@university.edu`), and initializes sample multi-cycle records for that default account when its assessments table is empty.
- **Single-Node SQLite Default:** Configured for local SQLite (`anxiety_research.db`) with `StaticPool`/thread-check settings; production multi-user scaling should switch `DATABASE_URL` to PostgreSQL.

---

## 13. Future Scope

1. **Real Student Data Collection & Longitudinal Validation:** Conduct IRB-approved campus pilot studies to replace synthetic ML training benchmarks with real student psychometric and follow-up outcome data.
2. **Real Audio Signal Processing & Speech-to-Text:** Integrate Whisper / `librosa` / Praat in `speech_service.py` to compute true server-side Words Per Minute, filler-word transcription (`"um"`, `"uh"`), vocal jitter, and pitch contours from uploaded recordings.
3. **Expanded & Context-Specific Questionnaires:** Introduce modular assessment banks tailored to technical project vivas, job interviews, group discussions, and virtual presentations.
4. **Improved AI Personalization & Adaptive Interventions:** Upgrade `nlp_analyzer.py` and `coach_agent.py` with privacy-preserving local transformer embeddings or fine-tuned open-weights SLMs, and use reinforcement learning / multi-cycle performance trends to dynamically adjust daily exercise pacing.
5. **Multi-Environment Deployment:** Add production `Dockerfile` / `Dockerfile.backend` definitions alongside PostgreSQL and HTTPS reverse-proxy hardening.

---

## 14. Author Information

- **Author:** Frinu P Sunny
- **GitHub:** [@frinupsunny](https://github.com/frinupsunny)
- **Email:** frinu43@gmail.com
- **Repository:** [SpeakEase-AI](https://github.com/frinupsunny/SpeakEase-AI)
