import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6] # completely blank layout

    # Color Palette
    PRIMARY = RGBColor(67, 56, 202)      # Indigo 700 (#4338CA)
    ACCENT = RGBColor(124, 58, 237)      # Purple 600 (#7C3AED)
    TEXT_DARK = RGBColor(15, 23, 42)     # Slate 900 (#0F172A)
    TEXT_MUTED = RGBColor(100, 116, 139) # Slate 500 (#64748B)
    TEXT_LIGHT = RGBColor(255, 255, 255) # White
    BG_CARD = RGBColor(248, 250, 252)    # Slate 50 (#F8FAFC)
    BORDER_COLOR = RGBColor(224, 231, 255) # Indigo 100 (#E0E7FF)
    SCRIPT_BG = RGBColor(238, 242, 255)  # Indigo 50 (#EEF2FF)
    SCRIPT_BORDER = RGBColor(199, 210, 254) # Indigo 200 (#C7D2FE)
    GREEN_ACCENT = RGBColor(16, 185, 129) # Emerald 500
    GOLD_ACCENT = RGBColor(245, 158, 11)  # Amber 500

    def add_header(slide, title_text, category_text="SPEAKEASE AI - WORKING PROJECT"):
        # Category Tracker
        cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.35))
        tf_cat = cat_box.text_frame
        tf_cat.word_wrap = True
        tf_cat.margin_left = tf_cat.margin_right = tf_cat.margin_top = tf_cat.margin_bottom = 0
        p_cat = tf_cat.paragraphs[0]
        p_cat.text = category_text.upper()
        p_cat.font.size = Pt(10)
        p_cat.font.bold = True
        p_cat.font.color.rgb = ACCENT

        # Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.72), Inches(11.7), Inches(0.65))
        tf_title = title_box.text_frame
        tf_title.word_wrap = True
        tf_title.margin_left = tf_title.margin_right = tf_title.margin_top = tf_title.margin_bottom = 0
        p_title = tf_title.paragraphs[0]
        p_title.text = title_text
        p_title.font.size = Pt(22)
        p_title.font.bold = True
        p_title.font.color.rgb = TEXT_DARK

    def add_footer_script(slide, script_text, slide_num, total_slides=12):
        # Native PowerPoint Speaker Notes
        notes_slide = slide.notes_slide
        text_frame = notes_slide.notes_text_frame
        text_frame.text = f"SLIDE {slide_num} SCRIPT:\n\n{script_text}"

        # Visible On-Slide Script Box at the bottom (Footer Note)
        footer_y = Inches(6.35)
        footer_h = Inches(0.9)
        footer_w = Inches(11.733)
        footer_x = Inches(0.8)

        # Container
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, footer_x, footer_y, footer_w, footer_h)
        shape.fill.solid()
        shape.fill.fore_color.rgb = SCRIPT_BG
        shape.line.color.rgb = SCRIPT_BORDER
        shape.line.width = Pt(1)

        # Label and Text
        tf = shape.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.2)
        tf.margin_right = Inches(0.2)
        tf.margin_top = Inches(0.08)
        tf.margin_bottom = Inches(0.08)
        
        p_label = tf.paragraphs[0]
        p_label.text = f"PRESENTER SCRIPT / FOOTER NOTE (Slide {slide_num} of {total_slides}):"
        p_label.font.size = Pt(8.5)
        p_label.font.bold = True
        p_label.font.color.rgb = PRIMARY

        p_text = tf.add_paragraph()
        p_text.text = script_text[:280] + ("..." if len(script_text) > 280 else "")
        p_text.font.size = Pt(8.5)
        p_text.font.color.rgb = TEXT_DARK

    assets_dir = "presentation_assets"

    # =========================================================================
    # SLIDE 1: TITLE SLIDE
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    
    # Left Hero Banner
    bg_left = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(7.5), Inches(7.5))
    bg_left.fill.solid()
    bg_left.fill.fore_color.rgb = RGBColor(245, 247, 255)
    bg_left.line.fill.background()

    # Title & Subtitle
    t_box = s1.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(6.2), Inches(4.5))
    tf = t_box.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "SPEAKEASE AI"
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = PRIMARY

    p2 = tf.add_paragraph()
    p2.text = "AI-Powered Public Speaking Anxiety Assessment & Personalized Intervention System"
    p2.font.size = Pt(18)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_DARK
    p2.space_before = Pt(14)

    p3 = tf.add_paragraph()
    p3.text = "A complete student-centered platform that diagnoses glossophobia root causes, provides 7-day interactive exercises, and builds genuine presentation confidence."
    p3.font.size = Pt(13)
    p3.font.color.rgb = TEXT_MUTED
    p3.space_before = Pt(12)

    # Badges container
    p4 = tf.add_paragraph()
    p4.text = "Key Highlights: 38-Question Multi-Factor Assessment  |  Multi-Modal AI Diagnosis  |  Adaptive 7-Day Cycles  |  AI Coach"
    p4.font.size = Pt(11)
    p4.font.bold = True
    p4.font.color.rgb = ACCENT
    p4.space_before = Pt(20)

    # Right side image (Hero transformation illustration)
    hero_img = os.path.join(assets_dir, "hero_illustration.jpg")
    if os.path.exists(hero_img):
        s1.shapes.add_picture(hero_img, Inches(7.7), Inches(1.2), width=Inches(5.0))

    s1_script = "Hello everyone. Today I am presenting SpeakEase AI, an intelligent web platform designed to help students overcome public speaking anxiety. Public speaking fear affects over 75% of college students, leading to presentation avoidance, trembling, and academic stress. SpeakEase AI solves this by diagnosing why a student feels anxious across 8 psychological dimensions, identifying the exact root cause with AI, and providing a personalized 7-day interactive practice cycle to build genuine speaking confidence."
    add_footer_script(s1, s1_script, 1)

    # =========================================================================
    # SLIDE 2: THE PROBLEM
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "The Problem: Why College Students Fear Public Speaking")

    # 3 Problem Cards
    col_w = Inches(3.64)
    gap = Inches(0.4)
    start_x = Inches(0.8)
    y_card = Inches(1.5)
    h_card = Inches(4.5)

    card_data_2 = [
        ("The Prevalence of Glossophobia", 
         "• Over 75% of students report acute anxiety before presentations.\n• Symptoms: Racing heart, tremors, voice cracks, and mental blank-outs.\n• Negative impact: Presentation avoidance, lower course grades, and reduced participation in seminars and interviews.",
         RGBColor(254, 242, 242), RGBColor(254, 202, 202)),
        ("The Flaw with Existing Solutions", 
         "• Generic tips fail: Saying 'just take a deep breath' or 'practice more' does not address unique personal triggers.\n• Traditional clinical therapy is expensive, intimidating, and rarely accessible for normal college students.\n• No individualized root-cause diagnostic mechanism exists in existing campus tools.",
         RGBColor(255, 251, 235), RGBColor(254, 240, 138)),
        ("The Need for Personalization", 
         "• Anxiety stems from distinct sources: one student fears peer judgment, another lacks prep structure, while a third experiences physical panic.\n• Targeted intervention is essential: interventions must specifically target the student's primary psychological trigger.",
         RGBColor(238, 242, 255), RGBColor(199, 210, 254))
    ]

    for i, (ctitle, cbody, cbg, cborder) in enumerate(card_data_2):
        cx = start_x + i * (col_w + gap)
        cshape = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, cx, y_card, col_w, h_card)
        cshape.fill.solid()
        cshape.fill.fore_color.rgb = cbg
        cshape.line.color.rgb = cborder
        cshape.line.width = Pt(1.5)

        ctf = cshape.text_frame
        ctf.word_wrap = True
        ctf.margin_left = ctf.margin_right = ctf.margin_top = ctf.margin_bottom = Inches(0.25)
        
        cp1 = ctf.paragraphs[0]
        cp1.text = ctitle
        cp1.font.size = Pt(15)
        cp1.font.bold = True
        cp1.font.color.rgb = TEXT_DARK

        cp2 = ctf.add_paragraph()
        cp2.text = cbody
        cp2.font.size = Pt(11.5)
        cp2.font.color.rgb = TEXT_DARK
        cp2.space_before = Pt(12)

    s2_script = "Most of us have experienced our heart pounding and our mind going blank right before giving a speech. In universities, over 75% of students suffer from this fear, known as glossophobia. However, common advice like 'just picture the audience in their underwear' or 'take a deep breath' fails because anxiety is deeply individualized. One student suffers from fear of evaluation, another has physical heart palpitations, and another lacks speech structure. Without diagnosing the root cause, generic advice is useless."
    add_footer_script(s2, s2_script, 2)

    # =========================================================================
    # SLIDE 3: PROPOSED SOLUTION & WORKFLOW
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "The Proposed Solution: An End-to-End AI Journey")

    # Left explanation box
    left_box = s3.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(4.5), Inches(4.5))
    ltf = left_box.text_frame
    ltf.word_wrap = True
    ltf.margin_left = ltf.margin_right = ltf.margin_top = ltf.margin_bottom = 0

    lp1 = ltf.paragraphs[0]
    lp1.text = "4-Stage Intelligent Workflow"
    lp1.font.size = Pt(16)
    lp1.font.bold = True
    lp1.font.color.rgb = PRIMARY

    stages = [
        ("1. Multi-Factor Assessment", "Student takes a 38-question assessment evaluating 8 root causes and speech background."),
        ("2. Multi-Modal AI Diagnosis", "AI fuses psychometric scores, NLP text analysis, and voice acoustics to detect primary root causes."),
        ("3. Interactive 7-Day Plan", "Personalized daily interactive drills (breathing, speech recording, cognitive worksheets, PREP framework)."),
        ("4. Adaptive Progression", "Follow-up assessment compares gains and automatically escalates to Cycle 2 with targeted drills.")
    ]
    for stitle, sdesc in stages:
        p = ltf.add_paragraph()
        p.text = f"• {stitle}: {sdesc}"
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_DARK
        p.space_before = Pt(10)

    # Right workflow diagram
    wf_img = os.path.join(assets_dir, "workflow_diagram.png")
    if os.path.exists(wf_img):
        s3.shapes.add_picture(wf_img, Inches(5.5), Inches(1.5), width=Inches(7.0))

    s3_script = "SpeakEase AI solves this challenge through a structured 4-step student journey. First, the student takes a 38-question assessment covering 8 distinct anxiety dimensions. Second, our AI engine fuses psychometric scores, NLP text analysis, and speech audio to pinpoint the exact root causes. Third, the student receives a customized 7-day plan with interactive daily exercises. Fourth, after completing the cycle, a follow-up assessment compares their progress and generates an adaptive next cycle."
    add_footer_script(s3, s3_script, 3)

    # =========================================================================
    # SLIDE 4: SYSTEM ARCHITECTURE
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "System Architecture: Modern Full-Stack Technology Stack")

    # Left text summary
    arch_box = s4.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(4.6), Inches(4.5))
    atf = arch_box.text_frame
    atf.word_wrap = True
    atf.margin_left = atf.margin_right = atf.margin_top = atf.margin_bottom = 0

    ap1 = atf.paragraphs[0]
    ap1.text = "Modular, Decoupled Architecture"
    ap1.font.size = Pt(16)
    ap1.font.bold = True
    ap1.font.color.rgb = PRIMARY

    tech_layers = [
        ("Frontend (Client)", "React 19 + TypeScript + Tailwind CSS + Lucide Icons. Provides a fast, responsive, purple/indigo themed interactive UI."),
        ("Backend (REST API)", "FastAPI (Python 3.14) providing asynchronous endpoints for assessment, AI diagnosis, cycle management, and chat."),
        ("Database (ORM)", "SQLite with SQLAlchemy ORM. Fully relational schema tracking users, assessments, factor scores, interventions, and practice history."),
        ("AI / ML Intelligence", "Scikit-learn classifiers (Random Forest, Gradient Boosting, Logistic Regression), Regex NLP semantic theme extractors, and acoustic prosody analyzers.")
    ]
    for ltitle, ldesc in tech_layers:
        p = atf.add_paragraph()
        p.text = f"• {ltitle}: {ldesc}"
        p.font.size = Pt(10.5)
        p.font.color.rgb = TEXT_DARK
        p.space_before = Pt(8)

    # Right Architecture Diagram
    arch_img = os.path.join(assets_dir, "architecture_diagram.png")
    if os.path.exists(arch_img):
        s4.shapes.add_picture(arch_img, Inches(5.6), Inches(1.5), width=Inches(6.9))

    s4_script = "Here is the technical architecture of SpeakEase AI. The presentation layer is built with React 19, TypeScript, and Tailwind CSS to give students an intuitive, accessible interface. The backend is powered by FastAPI in Python, providing high-performance REST APIs. Data is safely managed in an SQLite database using SQLAlchemy ORM. Finally, our intelligence layer runs Scikit-learn machine learning classifiers and multi-modal NLP engines to deliver personalized coaching."
    add_footer_script(s4, s4_script, 4)

    # =========================================================================
    # SLIDE 5: STEP 1 - 38-QUESTION ASSESSMENT & 8 FACTORS
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "Step 1: Diagnosing 8 Root Causes via 38 Questions")

    left_s5 = s5.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(6.0), Inches(4.5))
    s5_tf = left_s5.text_frame
    s5_tf.word_wrap = True
    s5_tf.margin_left = s5_tf.margin_right = s5_tf.margin_top = s5_tf.margin_bottom = 0

    p_s5_1 = s5_tf.paragraphs[0]
    p_s5_1.text = "Psychometrically Calibrated Scale (PRCA-24 / PRPSA)"
    p_s5_1.font.size = Pt(15)
    p_s5_1.font.bold = True
    p_s5_1.font.color.rgb = PRIMARY

    factors_desc = [
        ("Fear of Negative Evaluation", "Anticipating harsh judgment, criticism, or embarrassment."),
        ("Low Self-Confidence", "Feeling inadequate or doubting competence despite practice."),
        ("Physiological Symptoms", "Racing pulse, trembling, shallow breathing, dry mouth."),
        ("Lack of Preparation", "Unstructured speaking, disorganized thoughts, slide overload."),
        ("Communication Skills", "Articulation, filler words ('um/uh'), eye contact, pacing."),
        ("Social & Peer Pressure", "Heightened awareness of being watched by colleagues/audience."),
        ("Academic Pressure", "Fear of grade deductions or professor disapproval."),
        ("Previous Negative Experience", "Lingering memories of past freezes or negative presentations.")
    ]
    for fname, fdesc in factors_desc:
        p = s5_tf.add_paragraph()
        p.text = f"• {fname}: {fdesc}"
        p.font.size = Pt(10)
        p.font.color.rgb = TEXT_DARK
        p.space_before = Pt(4)

    # Right Radar Chart
    radar_img = os.path.join(assets_dir, "radar_factor_comparison.png")
    if os.path.exists(radar_img):
        s5.shapes.add_picture(radar_img, Inches(7.2), Inches(1.4), width=Inches(5.0))

    s5_script = "Our diagnostic assessment consists of 38 carefully calibrated questions based on established research scales like PRCA-24 and PRPSA. Rather than assigning a generic score, it measures 8 distinct root-cause factors such as Fear of Negative Evaluation, Physiological Panic, and Lack of Structure. Each factor has 4 targeted questions, plus 6 general speaking experience questions. This radar chart visualizes the student's unique anxiety profile so we know exactly where to intervene."
    add_footer_script(s5, s5_script, 5)

    # =========================================================================
    # SLIDE 6: STEP 2 - MULTI-MODAL AI DIAGNOSIS
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "Step 2: Multi-Modal AI Fusion & Explainable Insights")

    s6_box = s6.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(5.0), Inches(4.5))
    s6_tf = s6_box.text_frame
    s6_tf.word_wrap = True
    s6_tf.margin_left = s6_tf.margin_right = s6_tf.margin_top = s6_tf.margin_bottom = 0

    p_s6_1 = s6_tf.paragraphs[0]
    p_s6_1.text = "3-Way Multi-Modal Fusion Engine"
    p_s6_1.font.size = Pt(15)
    p_s6_1.font.bold = True
    p_s6_1.font.color.rgb = PRIMARY

    fusion_steps = [
        ("1. Psychometric Normalization", "Normalizes Likert responses into 0–100 factor scores; applies weighted formula blending experience and top acute triggers."),
        ("2. NLP Semantic Reflection Analysis", "Uses targeted regex emotional lexicons across 8 psychological dimensions to parse the student's written self-reflection for hidden themes."),
        ("3. Acoustic Speech Feature Extraction", "Measures speaking cadence (WPM), pause count, hesitation index, and vocal frequency modulation from voice recordings."),
        ("4. Explainable AI (XAI) Justifications", "Outputs transparent, non-clinical explanations of why each dominant factor was prioritized, building trust with the student.")
    ]
    for ftitle, fdesc in fusion_steps:
        p = s6_tf.add_paragraph()
        p.text = f"• {ftitle}: {fdesc}"
        p.font.size = Pt(10.5)
        p.font.color.rgb = TEXT_DARK
        p.space_before = Pt(8)

    # Right Card AI Diagnosis
    diag_img = os.path.join(assets_dir, "card_ai_diagnosis.png")
    if os.path.exists(diag_img):
        s6.shapes.add_picture(diag_img, Inches(6.0), Inches(1.5), width=Inches(6.5))

    s6_script = "Once the assessment is submitted, our Multi-Modal AI Fusion Engine takes over. It does not look at numbers in isolation. It analyzes the student's qualitative self-reflection using NLP to detect emotional themes like fear of looking foolish. It also analyzes voice recordings for speaking rate and hesitation pauses. By synthesizing psychometrics, text, and voice, the system outputs the top 3 dominant factors with an AI confidence rating and explainable, compassionate justifications."
    add_footer_script(s6, s6_script, 6)

    # =========================================================================
    # SLIDE 7: MACHINE LEARNING BENCHMARKS
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "Machine Learning Validation & Benchmark Results")

    # Table of ML results
    rows, cols = 4, 6
    left, top, width, height = Inches(0.8), Inches(1.5), Inches(11.7), Inches(2.2)
    table_shape = s7.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table

    headers = ["Model Architecture", "Accuracy", "Precision", "Recall", "F1 Score", "ROC-AUC"]
    for j, h in enumerate(headers):
        cell = table.cell(0, j)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = PRIMARY
        for p in cell.text_frame.paragraphs:
            p.font.bold = True
            p.font.size = Pt(11)
            p.font.color.rgb = TEXT_LIGHT
            p.alignment = PP_ALIGN.CENTER

    data = [
        ["Random Forest (100 Trees)", "82.0%", "82.4%", "90.3%", "86.2%", "88.5%"],
        ["Logistic Regression (L2)", "80.0%", "81.8%", "87.1%", "84.4%", "93.0%"],
        ["Gradient Boosting (GBDT)", "78.0%", "77.8%", "90.3%", "83.6%", "85.6%"]
    ]
    for i, row in enumerate(data, start=1):
        for j, val in enumerate(row):
            cell = table.cell(i, j)
            cell.text = val
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(248, 250, 252) if i % 2 == 1 else RGBColor(255, 255, 255)
            for p in cell.text_frame.paragraphs:
                p.font.size = Pt(10.5)
                p.alignment = PP_ALIGN.CENTER if j > 0 else PP_ALIGN.LEFT
                p.font.bold = (i == 1)

    # Summary Insights below table
    s7_sub = s7.shapes.add_textbox(Inches(0.8), Inches(4.0), Inches(11.7), Inches(2.0))
    tf7 = s7_sub.text_frame
    tf7.word_wrap = True
    
    p = tf7.paragraphs[0]
    p.text = "Key Validation Insights & Methodology:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = PRIMARY

    insights = [
        "Dataset & Split: Evaluated on 200 student research cohort samples using a 75% train / 25% test stratified split (random_state=42).",
        "High Sensitivity (90.3% Recall): In student wellness, high recall is vital to ensure zero high-anxiety students are mistakenly overlooked.",
        "Dominant Feature Importances: Feature importance confirms that Low Self-Confidence (26.4%–35.8%) and Fear of Negative Evaluation (24.9%–33.1%) account for more than 50% of the total predictive power."
    ]
    for ins in insights:
        p = tf7.add_paragraph()
        p.text = f"• {ins}"
        p.font.size = Pt(10.5)
        p.font.color.rgb = TEXT_DARK
        p.space_before = Pt(4)

    s7_script = "To validate our anxiety classification, we benchmarked three machine learning architectures on a 200-student dataset using a 75/25 stratified train-test split. Random Forest achieved 82% accuracy, an 86.2% F1 score, and 90.3% recall. In educational and mental health applications, high recall is essential because it guarantees that at-risk students are reliably detected. Feature importance analysis confirmed that Low Self-Confidence and Fear of Evaluation are the top two drivers of speaking anxiety."
    add_footer_script(s7, s7_script, 7)

    # =========================================================================
    # SLIDE 8: STEP 3 - INTERACTIVE 7-DAY INTERVENTION PLAN
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "Step 3: Interactive 7-Day Personalized Daily Activities")

    s8_box = s8.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(5.0), Inches(4.5))
    s8_tf = s8_box.text_frame
    s8_tf.word_wrap = True
    s8_tf.margin_left = s8_tf.margin_right = s8_tf.margin_top = s8_tf.margin_bottom = 0

    p = s8_tf.paragraphs[0]
    p.text = "From Static Checklist to Interactive Workspace"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = PRIMARY

    drills = [
        ("Day 1: 4-7-8 Breathing Chamber", "Visual expanding orb with 4s inhale, 7s hold, 8s exhale countdowns for vagus nerve activation."),
        ("Day 2: Thought Reframing Worksheet", "3-stage cognitive restructuring: Anxious Assumption -> Reality Check -> Verbal Pivot."),
        ("Day 3: PREP Outline Architect", "Structured speech builder: Hook -> 3 Key Points with evidence -> Actionable Takeaway."),
        ("Day 4: Browser Speech Recorder", "Native audio recorder with live timers, audio waveforms, and instant playback."),
        ("Day 5: Situational Judgment Quiz", "Real-world speaking dilemmas with pedagogical explanations and scoring."),
        ("Day 6: 5-Star Performance Rubric", "Self-evaluation across Projection, Posture, Structure, Composure, and Impact."),
        ("Confidence Tracking", "Pre- and post-confidence ratings (1–5 scale) and qualitative reflection saved on every single exercise.")
    ]
    for dtitle, ddesc in drills:
        p = s8_tf.add_paragraph()
        p.text = f"• {dtitle}: {ddesc}"
        p.font.size = Pt(10)
        p.font.color.rgb = TEXT_DARK
        p.space_before = Pt(4)

    # Right Card Intervention Plan
    plan_img = os.path.join(assets_dir, "card_intervention_plan.png")
    if os.path.exists(plan_img):
        s8.shapes.add_picture(plan_img, Inches(6.0), Inches(1.5), width=Inches(6.5))

    s8_script = "Rather than a simple passive checklist, SpeakEase AI provides working interactive daily exercises. On Day 1, students practice 4-7-8 parasympathetic breathing with an animated visual orb. On Day 2, they complete a cognitive reframing worksheet. On Day 3, they structure a speech using the PREP method. They can also record speech audio directly in their browser with instant playback, take scenario quizzes, and evaluate themselves on a 5-dimension rubric. Confidence is measured before and after every drill."
    add_footer_script(s8, s8_script, 8)

    # =========================================================================
    # SLIDE 9: ADAPTIVE MULTI-CYCLE PROGRESSION
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "Adaptive Multi-Cycle Progression & Difficulty Scaling")

    s9_box = s9.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(5.5), Inches(4.5))
    s9_tf = s9_box.text_frame
    s9_tf.word_wrap = True
    s9_tf.margin_left = s9_tf.margin_right = s9_tf.margin_top = s9_tf.margin_bottom = 0

    p = s9_tf.paragraphs[0]
    p.text = "Continuous Growth: Escalate Difficulty Across Cycles"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = PRIMARY

    cycles_info = [
        ("Cycle 1: Foundation (Tier 1)", "Focuses on physiological calming, mental grounding, and speech outlines. Establishes baseline confidence."),
        ("Follow-up Assessment Bridge", "Upon completing Day 7, students take a follow-up assessment. The system compares new factor scores with the baseline."),
        ("Stubborn Factor Detection", "If fear of evaluation drops significantly (-30 pts) but physiological symptoms remain elevated, the algorithm automatically flags stubborn factors."),
        ("Cycle 2: Application (Tier 2)", "Escalates exercise difficulty: introduces impromptu micro-talks, rapid rebuttal drills, and targeted reinforcement exercises."),
        ("Cycle 3+: Mastery (Tier 3)", "High-stakes presentation simulations, Q&A handling, and large-audience delivery rehearsal."),
        ("Progress Preservation", "All past cycles, completed worksheets, and session dates remain accessible for longitudinal student review.")
    ]
    for ctitle, cdesc in cycles_info:
        p = s9_tf.add_paragraph()
        p.text = f"• {ctitle}: {cdesc}"
        p.font.size = Pt(10)
        p.font.color.rgb = TEXT_DARK
        p.space_before = Pt(6)

    # Right side 3 Tier cards
    tier_x = Inches(6.6)
    tier_w = Inches(5.9)
    tier_h = Inches(1.2)
    tiers = [
        ("Tier 1: Foundation (Cycle 1)", "Physiological grounding, 4-7-8 breathwork, basic 3-point PREP structuring.", RGBColor(238, 242, 255), PRIMARY),
        ("Tier 2: Application & Challenge (Cycle 2)", "60-second impromptu sprints, audience perspective shift, targeted reinforcement.", RGBColor(255, 251, 235), GOLD_ACCENT),
        ("Tier 3: Mastery & High-Stakes (Cycle 3+)", "Rapid Q&A defense, complex topic chunking, vocal dynamic range mastery.", RGBColor(236, 253, 245), GREEN_ACCENT)
    ]
    for k, (ttitle, tbody, tbg, tborder) in enumerate(tiers):
        ty = Inches(1.5) + k * Inches(1.5)
        tshape = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, tier_x, ty, tier_w, tier_h)
        tshape.fill.solid()
        tshape.fill.fore_color.rgb = tbg
        tshape.line.color.rgb = tborder
        tshape.line.width = Pt(1.5)

        ttf = tshape.text_frame
        ttf.word_wrap = True
        ttf.margin_left = ttf.margin_right = ttf.margin_top = ttf.margin_bottom = Inches(0.12)
        
        tp1 = ttf.paragraphs[0]
        tp1.text = ttitle
        tp1.font.size = Pt(11.5)
        tp1.font.bold = True
        tp1.font.color.rgb = TEXT_DARK

        tp2 = ttf.add_paragraph()
        tp2.text = tbody
        tp2.font.size = Pt(9.5)
        tp2.font.color.rgb = TEXT_DARK
        tp2.space_before = Pt(2)

    s9_script = "Public speaking mastery is an ongoing journey that cannot be rushed in seven days. SpeakEase AI solves this through an adaptive multi-cycle engine. After completing Cycle 1, the student takes a follow-up assessment. The system evaluates their progress against their baseline. If cognitive anxiety has improved but physical tremors persist, Cycle 2 automatically incorporates targeted reinforcement drills with escalated Tier 2 difficulty. Students maintain a complete visual history of their multi-cycle evolution."
    add_footer_script(s9, s9_script, 9)

    # =========================================================================
    # SLIDE 10: AI SPEAKING COACH & PRACTICE LAB
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "AI Speaking Coach & Self-Paced Practice Lab")

    s10_box = s10.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(5.0), Inches(4.5))
    s10_tf = s10_box.text_frame
    s10_tf.word_wrap = True
    s10_tf.margin_left = s10_tf.margin_right = s10_tf.margin_top = s10_tf.margin_bottom = 0

    p = s10_tf.paragraphs[0]
    p.text = "24/7 Context-Aware Communication Guidance"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = PRIMARY

    coach_feats = [
        ("Root-Cause Context Integration", "The coach reads the student's actual assessment scores, adapting recommendations to their dominant fears."),
        ("Conversation History Memory", "Maintains dialogue context across turns, avoiding repetitive or generic coaching advice."),
        ("Extensive Exercise Catalog", "Recommends specialized micro-drills: 2-Second Strategic Pause, Vocal Phonation, Gaze Triangulation, Storyboard Mapping."),
        ("Structured Daily Routines", "Generates 10-minute morning vocal resonance and presentation day countdown schedules formatted in clean Markdown."),
        ("Ethical Non-Clinical Framing", "Clear ethical disclosures emphasizing educational coaching rather than psychiatric medical diagnosis.")
    ]
    for ctitle, cdesc in coach_feats:
        p = s10_tf.add_paragraph()
        p.text = f"• {ctitle}: {cdesc}"
        p.font.size = Pt(10.5)
        p.font.color.rgb = TEXT_DARK
        p.space_before = Pt(6)

    # Right Card Coach Chat
    chat_img = os.path.join(assets_dir, "card_coach_chat.png")
    if os.path.exists(chat_img):
        s10.shapes.add_picture(chat_img, Inches(6.0), Inches(1.5), width=Inches(6.5))

    s10_script = "Students also have access to an on-demand AI Speaking Coach and Practice Lab. Unlike generic conversational bots, our coach accesses the student's actual assessment results. If a student says they feel flustered during Q&A, the coach provides tailored techniques like the 2-second strategic pause drill. It also designs custom daily speaking routines and formats answers with clear bullet points. Every practice session is logged directly into the student's longitudinal progress record."
    add_footer_script(s10, s10_script, 10)

    # =========================================================================
    # SLIDE 11: LONGITUDINAL PROGRESS & STUDENT ANALYTICS
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    add_header(s11, "Student Analytics: Visualizing Real Progress Over Time")

    s11_box = s11.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(5.0), Inches(4.5))
    s11_tf = s11_box.text_frame
    s11_tf.word_wrap = True
    s11_tf.margin_left = s11_tf.margin_right = s11_tf.margin_top = s11_tf.margin_bottom = 0

    p = s11_tf.paragraphs[0]
    p.text = "Data-Driven Confidence Transformation"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = PRIMARY

    prog_points = [
        ("Baseline vs Follow-Up Comparison", "Side-by-side overall anxiety score tracking (e.g., 76.8 High -> 52.4 Moderate -> 34.0 Low)."),
        ("Factor-by-Factor Delta Tracking", "Bar and radar visualizations demonstrating exact percentage reductions across all 8 root-cause dimensions."),
        ("Practice Hours & Session Logging", "Real-time accumulation of practice minutes, completed activities, and speech recordings."),
        ("Confidence Trajectory Tracking", "Tracks average confidence ratings before and after exercises, proving tangible psychological gains."),
        ("Psychological Momentum", "Replacing subjective fear with objective, measurable progress charts encourages sustained engagement.")
    ]
    for ptitle, pdesc in prog_points:
        p = s11_tf.add_paragraph()
        p.text = f"• {ptitle}: {pdesc}"
        p.font.size = Pt(10.5)
        p.font.color.rgb = TEXT_DARK
        p.space_before = Pt(6)

    # Right Landing App screenshot
    app_img = os.path.join(assets_dir, "app_landing.png")
    if os.path.exists(app_img):
        s11.shapes.add_picture(app_img, Inches(6.0), Inches(1.6), width=Inches(6.5))

    s11_script = "On the Progress Dashboard, students can visually track their evolution. They can compare their initial baseline score against their latest follow-up score, view a radar chart showing how their anxiety triggers diminished, and track total accumulated rehearsal minutes. Seeing real data proving that their fear of evaluation dropped from 86% to 56% provides enormous psychological encouragement and replaces imposter syndrome with authentic presentation confidence."
    add_footer_script(s11, s11_script, 11)

    # =========================================================================
    # SLIDE 12: CONCLUSION & FUTURE SCOPE
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    add_header(s12, "Conclusion & Future Horizons")

    col_w = Inches(5.6)
    gap = Inches(0.5)

    # Left Card: Summary of What We Delivered
    left_card = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), col_w, Inches(4.5))
    left_card.fill.solid()
    left_card.fill.fore_color.rgb = RGBColor(248, 250, 252)
    left_card.line.color.rgb = BORDER_COLOR
    left_card.line.width = Pt(1.5)

    ltf = left_card.text_frame
    ltf.word_wrap = True
    ltf.margin_left = ltf.margin_right = ltf.margin_top = ltf.margin_bottom = Inches(0.25)
    
    lp1 = ltf.paragraphs[0]
    lp1.text = "Project Summary & Achievements"
    lp1.font.size = Pt(15)
    lp1.font.bold = True
    lp1.font.color.rgb = PRIMARY

    achievements = [
        "First dedicated student-centered platform diagnosing 8 root causes of public speaking anxiety.",
        "Validated 38-question psychometric instrument backed by PRCA-24 and PRPSA research scales.",
        "Multi-modal AI diagnosis synthesizing psychometrics, NLP reflection text, and voice acoustics.",
        "Supervised ML classification achieving 82% accuracy, 90.3% recall, and 86.2% F1 score.",
        "Interactive 7-day daily activity suites with browser audio recording, 4-7-8 breathing, and worksheets.",
        "Adaptive multi-cycle engine with escalating difficulty tiers and reinforcement drills."
    ]
    for ach in achievements:
        p = ltf.add_paragraph()
        p.text = f"✓ {ach}"
        p.font.size = Pt(10)
        p.font.color.rgb = TEXT_DARK
        p.space_before = Pt(6)

    # Right Card: Future Scope
    right_card = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.9), Inches(1.5), col_w, Inches(4.5))
    right_card.fill.solid()
    right_card.fill.fore_color.rgb = RGBColor(238, 242, 255)
    right_card.line.color.rgb = SCRIPT_BORDER
    right_card.line.width = Pt(1.5)

    rtf = right_card.text_frame
    rtf.word_wrap = True
    rtf.margin_left = rtf.margin_right = rtf.margin_top = rtf.margin_bottom = Inches(0.25)

    rp1 = rtf.paragraphs[0]
    rp1.text = "Future Scope & Enhancements"
    rp1.font.size = Pt(15)
    rp1.font.bold = True
    rp1.font.color.rgb = ACCENT

    future_points = [
        "Real-Time Video Facial Emotion Recognition: Integrate WebRTC with OpenCV / MediaPipe to track eye contact and posture live.",
        "Immersive Virtual Reality (VR) Desensitization: Simulate realistic auditorium stages with animated audiences for gradual exposure therapy.",
        "Multi-Lingual & Accent Support: Support regional languages and speech patterns for international students.",
        "Wearable IoT Heart-Rate Integration: Pair with smartwatches to monitor real-time heart rate variability (HRV) during practice talks.",
        "Peer Practice & Collaborative Hub: Safe peer-to-peer micro-presentation sessions with structured constructive feedback."
    ]
    for fut in future_points:
        p = rtf.add_paragraph()
        p.text = f"★ {fut}"
        p.font.size = Pt(10)
        p.font.color.rgb = TEXT_DARK
        p.space_before = Pt(6)

    s12_script = "In conclusion, SpeakEase AI transforms public speaking from a source of dread into a structured, achievable skill. By diagnosing the exact root cause of anxiety, delivering engaging daily interactive exercises, and adapting difficulty across multi-week cycles, we empower students to find their authentic voice. Looking forward, we aim to integrate virtual reality audience simulations and real-time webcam facial analysis. Thank you very much for your time, and I am now happy to take any questions."
    add_footer_script(s12, s12_script, 12)

    # Save presentation
    output_filename = "SpeakEase_AI_Working_Project.pptx"
    prs.save(output_filename)
    print(f"Presentation successfully created: {output_filename}")

    # Also try to update SpeakEase_AI_Final_Presentation.pptx if not locked by PowerPoint
    copy_filename = "SpeakEase_AI_Final_Presentation.pptx"
    try:
        prs.save(copy_filename)
        print(f"Presentation copy created: {copy_filename}")
    except PermissionError:
        print(f"Notice: '{copy_filename}' is currently open in PowerPoint. '{output_filename}' was created and is ready to use.")

if __name__ == "__main__":
    create_presentation()
