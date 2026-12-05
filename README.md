# SpeakEase AI: AI-Driven Identification of Root Causes of Public Speaking Anxiety among Students for Personalized Intervention

An academic research prototype and intelligent student support platform designed to identify multi-factorial contributors to public speaking anxiety and synthesize personalized, non-clinical intervention pathways.

---

## 📌 Executive Summary

Public speaking anxiety (glossophobia) is one of the most widespread challenges encountered by collegiate students, directly impacting seminar delivery, group project participation, oral examinations, and career confidence. However, the root triggers vary markedly between individuals:
- Some students suffer from **Fear of Negative Evaluation** or dread of making visible mistakes.
- Others experience **Low Self-Confidence** and negative peer comparisons.
- Others are hindered by **Past Negative Experiences**, **Lack of Preparation**, **Communication Skills Apprehension**, **Autonomic Physiological Arousal** (tachycardia, tremors), **Social Peer Pressure**, or **High Academic Stakes**.

Generic public speaking advice fails because it treats all anxiety identically. **SpeakEase AI** bridges this gap by combining:
1. **Rigorous Statistical Psychometrics:** Quantifying Likert-scale responses, factor means, medians, and standard deviations.
2. **Explainable AI Multi-Modal Fusion:** Synthesizing survey data, qualitative NLP text analysis of student self-reflections, demographic variables, and acoustic speech prosody into ranked, explainable root causes.
3. **Personalized Interventions:** Dynamically generating a 7-Day Speaking Improvement Plan with guided low-stakes practice drills, parasympathetic breathing calibration, and longitudinal reassessments.
4. **Institutional Researcher Analytics:** Providing an anonymized research dashboard with cohort distributions, cross-tabulations, ML model benchmarks (Logistic Regression, Random Forest, Gradient Boosting), and CSV data export.

> **Ethical & Non-Clinical Disclaimer:**  
> This platform is an academic research prototype. It does **not** provide psychiatric or medical diagnoses (such as DSM-5 Social Anxiety Disorder). All outputs are framed as *"estimated anxiety levels"*, *"possible contributing factors"*, and *"educational recommendations"*.

---

## 🏛️ System Architecture

```text
                                  +------------------------------+
                                  |     Vite + React + TS UI     |
                                  |  (Desktop & Mobile Responsive)|
                                  +--------------+---------------+
                                                 | REST APIs (JWT)
                                                 v
+--------------------------------------------------------------------------------------------------+
|                                    FastAPI Application Backend                                    |
|                                                                                                  |
|  +--------------------+   +-----------------------+   +-------------------+   +----------------+ |
|  | Authentication &   |   | Statistical Psychometric|   | Multi-Modal AI    |   | Personalized   | |
|  | Anonymized Profile |   | Scoring Engine        |   | Root-Cause Engine |   | Intervention   | |
|  +--------------------+   +-----------------------+   +-------------------+   +----------------+ |
|                                                                                                  |
|  +--------------------+   +-----------------------+   +-------------------+   +----------------+ |
|  | NLP Thematic Text  |   | Speech Prosody        |   | Explainable AI    |   | Research & ML  | |
|  | Analysis Layer     |   | Acoustic Extractor    |   | (XAI) Generator   |   | Benchmarks     | |
|  +--------------------+   +-----------------------+   +-------------------+   +----------------+ |
+------------------------------------------------+-------------------------------------------------+
                                                 |
                                                 v
                                  +------------------------------+
                                  |      SQLite / PostgreSQL     |
                                  |      Relational Database     |
                                  +------------------------------+
```

---

## 🔬 Separation of Scientific Methods

| Component | Scientific Paradigm | Methodology Used | Label in User Interface |
|---|---|---|---|
| **Questionnaire Scoring** | Statistical Psychometrics | Likert factor means, standard deviations, normalized 0–100 scale | `Calculated Statistically` |
| **Reflection Analysis** | Natural Language Processing | Thematic cue extraction & confidence scoring | `AI / NLP Thematic Analysis` |
| **Speech Evaluation** | Acoustic Prosody Analysis | Words-per-minute pacing, hesitation ratio, pause counts | `Acoustic Feature Extraction` |
| **Root-Cause Synthesis** | Multi-Modal AI Fusion | Contextual weighting, demographic correlation, factor ranking | `AI-Identified Root Causes` |
| **Explainability (XAI)** | Explainable AI | Quantitative evidence + qualitative quote attribution | `Explainable AI Rationale` |
| **Cohort Risk Models** | Machine Learning Classifiers | Logistic Regression, Random Forest, Gradient Boosting | `ML Classification Benchmarks` |

---

## 🚀 Quick Start Guide

### Prerequisites
- **Python 3.10+** (tested on Python 3.10 – 3.14)
- **Node.js 18+** and **npm 9+**

### 1. Backend Setup
```bash
# Navigate to the project root directory
cd Anxiety

# Install backend dependencies
python -m pip install -r backend/requirements.txt

# Start the FastAPI server
python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload
```
*Backend runs at `http://127.0.0.1:8000` (Interactive API docs at `http://127.0.0.1:8000/docs`).*

### 2. Frontend Setup
```bash
# In a separate terminal, navigate to the frontend directory
cd Anxiety/frontend

# Install frontend dependencies (if not already installed)
npm install

# Start the Vite development server
npm run dev -- --host 127.0.0.1 --port 5173
```
*Frontend runs at `http://127.0.0.1:5173`.*

---

## 👥 User & Researcher Access

The system supports role-based registration and authentication for both students and researchers:

### 1. Student Participants
- Register with student name, academic course, year of study, and demographic parameters.
- Take empirical questionnaires (PRCA-24, FNE, PSC-SE, Negative Past Experience).
- Complete speaking voice assessments (pitch, jitter, shimmer, speaking rate) and qualitative NLP reflection.
- Receive personalized explainable root-cause diagnosis and multi-day intervention action plans.

### 2. Research Investigators / Administrators
- Register with researcher credentials to access the Institutional Analytics Portal.
- View population cohort distributions, ML performance benchmarks, correlation matrices, and export anonymized research data for external statistical tools (R / SPSS).

---

## 🧪 Automated Test Suite

A comprehensive end-to-end Python test script is included to validate all 11 scientific modules:

```bash
python test_system.py
```

**Test Coverage:**
1. Backend health check & CORS verification
2. Student JWT authentication & profile loading
3. Researcher admin authentication
4. Informed consent state recording
5. 38 standardized research questionnaire retrieval
6. Live assessment submission & Likert calculation
7. Real-time NLP thematic text analysis
8. Acoustic speech prosody feature extraction
9. Multi-modal AI fusion & Explainable AI generation
10. Longitudinal progress tracking (Pre vs Post comparison)
11. Researcher cohort analytics & ML benchmark evaluation
12. Anonymized research dataset CSV generation

---

## 📊 Anonymized Research Dataset & ML Models

The system includes a 120-participant synthetic research dataset adhering to collegiate demographic distributions:
- **Demographics:** Age brackets (18–20, 21–23, 24–26, 27+), Gender, Course disciplines, Academic year (Year 1 to Postgraduate).
- **Behavioral Variables:** Presentation frequency and prior speaking exposure.
- **Factor Dimensions:** Fear of Evaluation, Self-Confidence, Past Negative Experiences, Lack of Preparation, Communication Skills, Physiological Symptoms, Social Pressure, Academic Stakes.

### Machine Learning Benchmark Results

| Model Algorithm | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
|---|---|---|---|---|---|
| **Logistic Regression** | 0.867 | 0.895 | 0.895 | 0.895 | 0.967 |
| **Random Forest** | 0.833 | 0.818 | 0.947 | 0.878 | 0.938 |
| **Gradient Boosting** | 0.900 | 0.900 | 0.947 | 0.923 | 0.919 |

> **Real Data Integration:**  
> When field research data is gathered from student questionnaires, it can be imported into the SQLite/PostgreSQL database or uploaded to `/api/research/retrain-models`. The scikit-learn training pipeline immediately updates model weights without modifying backend business logic.

---

## 📱 Mobile & Desktop User Experience

- **Desktop Experience:** Multi-column layout with sidebar navigation, glassmorphism panels, radar charts, digital timers, and full-width research dashboards.
- **Mobile Experience:** Fixed bottom navigation bar with 5 primary touch points (`Home`, `Assess`, `Practice`, `Coach`, `Progress`), large tap targets, and swipe-friendly multi-step assessment forms.

---

## 🔒 Privacy & Ethical Protocols

1. **Informed Consent Gate:** Students must accept research disclosures before questionnaire submission.
2. **Anonymous Identifiers:** All participant records utilize decoupled alphanumeric identifiers (`PSA-2026-XXXX`).
3. **No Direct PII in Analytics:** Institutional exports contain only demographic categories and factor scores.
4. **Data Sovereignty:** Students have access to view, update, and manage their research profile parameters.

---

## 🗺️ Roadmap & Future Enhancements

- [ ] Real-time browser WebSocket speech emotion & pitch analysis.
- [ ] Direct institutional LMS integration (Canvas, Moodle, Blackboard).
- [ ] Multilingual support for non-native English collegiate speakers.
- [ ] Longitudinal multi-cohort ANOVA and MANOVA statistical significance testing.
