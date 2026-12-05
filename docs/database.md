# Database Schema Documentation

## Relational Schema Design for Public Speaking Anxiety Research Platform

Database: **SQLite** (Development / Demonstration) / **PostgreSQL** (Production Compatible)

---

### Entity Relationship Diagram (ERD)

```text
  +------------------+          1:1          +-------------------+
  |      users       +---------------------->+  student_profiles |
  +--------+---------+                       +-------------------+
           |
           | 1:N
           v
  +--------+---------+          1:N          +-------------------+
  |   assessments    +---------------------->+ assessment_responses
  +--------+---------+                       +-------------------+
           |
           | 1:N
           v
  +--------+---------+          1:1          +-------------------+
  |  factor_scores   |          +----------->+    ai_analyses    |
  +------------------+          |            +-------------------+
                                | 1:1
                                v
                       +-------------------+
                       |  speech_analyses  |
                       +-------------------+

  +------------------+          1:N          +-------------------+
  |      users       +---------------------->+ student_interventions
  +--------+---------+                       +-------------------+
           |
           | 1:N
           v
  +------------------+
  | practice_sessions|
  +------------------+
```

---

### Table Details

#### 1. `users`
| Column | Type | Constraints | Description |
|---|---|---|---|
| `id` | Integer | PK, Auto Increment | Unique internal identifier |
| `name` | String(100) | Not Null | User display name |
| `email` | String(120) | Unique, Index, Not Null | User login email |
| `password_hash` | String(255) | Not Null | Bcrypt hashed credential |
| `role` | String(20) | Default: 'student' | 'student' or 'researcher' |
| `participant_id` | String(50) | Unique, Index, Not Null | Decoupled anonymous research code |
| `created_at` | DateTime | Default: UTC Now | Account registration timestamp |

#### 2. `student_profiles`
| Column | Type | Constraints | Description |
|---|---|---|---|
| `id` | Integer | PK, Auto Increment | Primary key |
| `user_id` | Integer | FK (`users.id`) | Linked student account |
| `age_group` | String(20) | Default: '18-22' | Age bracket category |
| `gender` | String(30) | Default: 'Prefer not to say' | Demographic gender |
| `course` | String(100) | Not Null | Discipline of study |
| `year_of_study` | String(20) | Not Null | Academic standing (Year 1–4, PG) |
| `institution` | String(150) | Not Null | University or college name |
| `presentation_frequency` | String(50) | Not Null | Speaking frequency |
| `previous_experience` | String(50) | Not Null | Minimal, Low, Moderate, Frequent |
| `env_preference` | String(50) | Not Null | Classroom, seminar, online |
| `consent_given` | Boolean | Default: False | Informed research consent flag |
| `consent_date` | DateTime | Nullable | Timestamp of consent verification |

#### 3. `questions`
| Column | Type | Constraints | Description |
|---|---|---|---|
| `id` | Integer | PK, Auto Increment | Primary key |
| `code` | String(20) | Unique, Index | Scientific code (e.g. FNE1, LSC2) |
| `factor` | String(100) | Index, Not Null | Evaluated root cause category |
| `question_text` | String(300) | Not Null | Psychometric questionnaire prompt |
| `question_type` | String(30) | Default: 'likert_5' | Scale definition |
| `section` | String(50) | Not Null | 'experience' or 'root_cause' |
| `weight` | Float | Default: 1.0 | Factor contribution weighting |
| `active` | Boolean | Default: True | Questionnaire item status |

#### 4. `assessments`
| Column | Type | Constraints | Description |
|---|---|---|---|
| `id` | Integer | PK, Auto Increment | Primary key |
| `student_id` | Integer | FK (`users.id`) | Foreign key to user |
| `participant_id` | String(50) | Index, Not Null | Anonymized identifier |
| `assessment_type` | String(30) | Default: 'initial' | 'initial' or 'followup' |
| `assessment_date` | DateTime | Default: UTC Now | Submission date |
| `anxiety_score` | Float | Not Null | Normalized score (0–100) |
| `anxiety_level` | String(30) | Not Null | Very Low, Low, Moderate, High, Very High |
| `stat_mean` | Float | Nullable | Descriptive mean |
| `stat_std` | Float | Nullable | Standard deviation |
| `stat_median` | Float | Nullable | Descriptive median |
| `self_reflection` | Text | Nullable | Narrative student statement |
| `has_speech_analysis` | Boolean | Default: False | Audio evaluation flag |
| `is_demo_data` | Boolean | Default: False | Synthetic / Demo tag |

#### 5. `assessment_responses`
| Column | Type | Constraints | Description |
|---|---|---|---|
| `id` | Integer | PK, Auto Increment | Primary key |
| `assessment_id` | Integer | FK (`assessments.id`) | Foreign key |
| `question_id` | Integer | FK (`questions.id`) | Foreign key |
| `response_value` | Integer | Not Null | Likert rating (1 to 5) |

#### 6. `factor_scores`
| Column | Type | Constraints | Description |
|---|---|---|---|
| `id` | Integer | PK, Auto Increment | Primary key |
| `assessment_id` | Integer | FK (`assessments.id`) | Foreign key |
| `factor_name` | String(100) | Not Null | Dimension label |
| `score` | Float | Not Null | Percentage rating (0–100%) |
| `rank` | Integer | Not Null | Priority ranking (1 to 8) |

#### 7. `ai_analyses`
| Column | Type | Constraints | Description |
|---|---|---|---|
| `id` | Integer | PK, Auto Increment | Primary key |
| `assessment_id` | Integer | FK (`assessments.id`) | Linked assessment |
| `model_name` | String(100) | Not Null | Model architecture version |
| `prediction` | String(50) | Not Null | Predicted risk level |
| `confidence` | Float | Not Null | Confidence index (0.00–1.00) |
| `top_factors_json` | Text | Not Null | Serialized top root causes |
| `explanation_json` | Text | Not Null | Explainable AI rationale & evidence |
| `nlp_themes_json` | Text | Nullable | Extracted semantic themes |
| `recommendation_summary` | Text | Nullable | Clinical-free recommendation narrative |

#### 8. `speech_analyses`
| Column | Type | Constraints | Description |
|---|---|---|---|
| `id` | Integer | PK, Auto Increment | Primary key |
| `assessment_id` | Integer | FK (`assessments.id`) | Linked assessment |
| `duration_seconds` | Float | Default: 60.0 | Audio recording duration |
| `speech_rate_wpm` | Float | Not Null | Words per minute |
| `pause_count` | Integer | Not Null | Distinct hesitation pauses |
| `filler_word_count` | Integer | Not Null | Hesitation tokens ('um', 'uh') |
| `confidence_score` | Float | Not Null | Acoustic model confidence |
| `pitch_variation_hz` | Float | Not Null | Fundamental frequency variation |
| `hesitation_index` | Float | Not Null | Hesitation metric (0.0–1.0) |
| `analysis_result_json` | Text | Not Null | Serialized prosody features |

#### 9. `student_interventions`
| Column | Type | Constraints | Description |
|---|---|---|---|
| `id` | Integer | PK, Auto Increment | Primary key |
| `student_id` | Integer | FK (`users.id`) | Student recipient |
| `assessment_id` | Integer | FK (`assessments.id`) | Generating assessment |
| `plan_title` | String(150) | Not Null | Schedule heading |
| `plan_json` | Text | Not Null | 7-day task schedule & details |
| `status` | String(30) | Default: 'in_progress' | 'in_progress' or 'completed' |
| `completion_percentage` | Float | Default: 0.0 | Progress indicator (0–100%) |
| `started_at` | DateTime | Default: UTC Now | Start timestamp |
| `completed_at` | DateTime | Nullable | Completion timestamp |

#### 10. `practice_sessions`
| Column | Type | Constraints | Description |
|---|---|---|---|
| `id` | Integer | PK, Auto Increment | Primary key |
| `student_id` | Integer | FK (`users.id`) | Participating student |
| `activity_name` | String(100) | Not Null | Drill name |
| `category` | String(100) | Not Null | Drill discipline |
| `duration_seconds` | Integer | Not Null | Logged practice time |
| `completion_status` | String(30) | Default: 'completed' | Status |
| `notes` | Text | Nullable | Self-reflection notes |
| `created_at` | DateTime | Default: UTC Now | Session timestamp |
