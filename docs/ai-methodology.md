# AI & Research Methodology Document

## AI-Driven Identification of Root Causes of Public Speaking Anxiety among Students for Personalized Intervention

---

## 1. Research Principles & Foundations

Public speaking apprehension is a multi-dimensional construct with cognitive, affective, physiological, and behavioral components. Traditional assessment methodologies (such as PRCA-24) provide a monolithic aggregate score indicating overall anxiety, but fail to disentangle **why** an individual student experiences anxiety.

This research system addresses this limitation through a two-stage methodology:
1. **Separation of Statistical Psychometrics from AI Inference:**
   - Raw survey data is compiled using standard psychometric normalization (0–100 scale), calculating factor means, medians, and standard deviations.
   - Machine learning and NLP algorithms subsequently synthesize qualitative cues, speech acoustic features, and demographic risk variables to prioritize root causes.
2. **Explainable AI (XAI):**
   - The AI avoids "black box" conclusions by explicitly attributing every identified root cause to specific survey items, textual excerpts from the student's self-reflection, and contextual risk factors.

---

## 2. Statistical Psychometric Engine

The questionnaire evaluates 38 structured items across 8 factor dimensions:

$$\text{Factor Score} = \frac{\bar{x}_{\text{factor}} - 1}{4} \times 100$$

Where $\bar{x}_{\text{factor}}$ is the weighted mean of responses on a 1-to-5 Likert scale (1 = Strongly Disagree, 5 = Strongly Agree). Inverted items (such as general comfort) are transformed prior to calculation:

$$x_{\text{effective}} = 6 - x_{\text{raw}}$$

### Overall Anxiety Score (Composite Index)
The composite Research Prototype Score blends overall exposure/avoidance frequency ($E$), the top 3 highest-ranking factor scores ($T_3$), and the overall factor mean ($M$):

$$\text{Anxiety Score} = 0.40 \cdot E + 0.35 \cdot \bar{T}_3 + 0.25 \cdot M$$

### Thresholds (Configurable)
- `0 – 20`: Very Low
- `21 – 40`: Low
- `41 – 60`: Moderate
- `61 – 80`: High
- `81 – 100`: Very High

---

## 3. Natural Language Processing (NLP) Layer

Students provide an optional open-ended narrative response to the prompt:  
*"What is the biggest difficulty you experience when speaking publicly?"*

### Thematic Extraction Pipeline
1. **Preprocessing:** Lowercasing, tokenization, and regex-based lemmatized keyword extraction.
2. **Lexical Mapping:** Matching against specialized anxiety domain lexicons:
   - *Fear of Negative Evaluation:* "judge", "criticize", "laugh", "embarrass", "stupid", "mistake"
   - *Low Self-Confidence:* "doubt", "shy", "inferior", "not good enough", "fail", "insecure"
   - *Previous Negative Experience:* "trauma", "blanked", "froze", "laughed at", "last time"
   - *Lack of Preparation:* "unprepared", "forget", "blank", "slides", "notes", "structure"
   - *Communication Skills:* "stutter", "mumble", "words", "eye contact", "articulate", "voice"
   - *Physiological Symptoms:* "heart", "racing", "tremble", "sweat", "breath", "panic"
   - *Social Pressure:* "peers", "classmates", "everyone", "staring", "spotlight", "crowd"
   - *Academic Pressure:* "grade", "marks", "gpa", "professor", "fail course", "assignment"
3. **Confidence Scoring:** Computed based on thematic token density:
   $$\text{Confidence} = \min(0.95, 0.65 + 0.12 \cdot k)$$
   where $k$ is the number of distinct thematic tokens observed.

---

## 4. Speech Acoustic & Prosody Extractor

The prototype includes an acoustic feature extraction layer designed to capture vocal indicators associated with sympathetic nervous arousal:
- **Speech Rate (Words Per Minute):** Pacing above 155 wpm suggests anticipatory sympathetic arousal; pacing below 105 wpm indicates cognitive hesitation pauses.
- **Pause Frequency & Hesitation Index:** Captures prolonged silent intervals (> 1.5s) and verbal hesitation tokens ("um", "uh", "like").
- **Pitch Micro-Variation:** Fundamental frequency modulation ($F_0$) indicating vocal chord tension.

---

## 5. Multi-Modal AI Fusion Layer

The AI Fusion Layer synthesizes:
1. Normalized statistical factor score vector $S \in \mathbb{R}^8$
2. Demographic and presentation exposure variables $D$
3. NLP thematic vector $N$
4. Acoustic prosody features $A$

Adjusted factor weight:
$$W_i = S_i + \Delta_{\text{NLP}, i} + \Delta_{\text{Acoustic}, i}$$

The engine ranks factors in descending order of $W_i$, isolating the **Top 3 Primary Root Causes** with individual percentage contributions.

---

## 6. Machine Learning Model Evaluation Benchmarks

The platform trains and evaluates three distinct classification algorithms predicting high-risk anxiety categories on benchmark research data:
1. **Logistic Regression:** Serves as a transparent linear baseline.
2. **Random Forest Classifier:** Captures non-linear feature interactions and generates Gini feature importances.
3. **Gradient Boosting (XGBoost baseline):** Iterative boosted decision trees optimizing pseudo-residual gradients.

### Performance Metrics on Cohort Data (n=120)
- **Accuracy:** Proportion of correctly classified risk categories.
- **Precision:** $\frac{TP}{TP + FP}$
- **Recall:** $\frac{TP}{TP + FN}$
- **F1-Score:** Harmonic mean of precision and recall.
- **ROC-AUC:** Area under the Receiver Operating Characteristic curve.

---

## 7. Transition from Synthetic Data to Real Research Data

The architecture isolates the demo dataset generator from the analytical pipeline:
```text
Synthetic Dataset Generator  --->  [SQLite Database]  <---  Student Survey Form
          |                                                       |
          +------------------> [ML Training Pipeline] <-----------+
                                          |
                                          v
                              [Validated AI System]
```
When real research data is collected:
1. Real student records populate the `assessments` and `factor_scores` tables.
2. The endpoint `POST /api/research/retrain-models` trains directly on real participant records.
3. Model evaluation metrics reflect genuine institutional data distributions without architectural modifications.
