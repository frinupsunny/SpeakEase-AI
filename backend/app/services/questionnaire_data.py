QUESTIONNAIRE_ITEMS = [
    # Section A: Public Speaking Experience
    {
        "code": "EXP1",
        "factor": "Public Speaking Experience",
        "question_text": "How often do you participate in public speaking activities?",
        "question_type": "likert_5",
        "section": "experience",
        "weight": 1.0
    },
    {
        "code": "EXP2",
        "factor": "Public Speaking Experience",
        "question_text": "How comfortable do you feel when asked to speak in front of a group?",
        "question_type": "likert_5_inverted",
        "section": "experience",
        "weight": 1.0
    },
    {
        "code": "EXP3",
        "factor": "Public Speaking Experience",
        "question_text": "How often do you actively seek to avoid or delay presentations?",
        "question_type": "likert_5",
        "section": "experience",
        "weight": 1.0
    },
    {
        "code": "EXP4",
        "factor": "Public Speaking Experience",
        "question_text": "How nervous do you typically feel before speaking in public?",
        "question_type": "likert_5",
        "section": "experience",
        "weight": 1.0
    },
    {
        "code": "EXP5",
        "factor": "Public Speaking Experience",
        "question_text": "How nervous or uncomfortable do you feel while you are speaking?",
        "question_type": "likert_5",
        "section": "experience",
        "weight": 1.0
    },
    {
        "code": "EXP6",
        "factor": "Public Speaking Experience",
        "question_text": "How much do you dwell on perceived flaws after delivering a speech?",
        "question_type": "likert_5",
        "section": "experience",
        "weight": 1.0
    },

    # Factor 1: Fear of Negative Evaluation
    {
        "code": "FNE1",
        "factor": "Fear of Negative Evaluation",
        "question_text": "I worry that audience members will critically judge my speaking ability.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.2
    },
    {
        "code": "FNE2",
        "factor": "Fear of Negative Evaluation",
        "question_text": "I am intensely afraid of making noticeable mistakes in front of others.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.2
    },
    {
        "code": "FNE3",
        "factor": "Fear of Negative Evaluation",
        "question_text": "I frequently worry about experiencing humiliation or embarrassment during presentations.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.1
    },
    {
        "code": "FNE4",
        "factor": "Fear of Negative Evaluation",
        "question_text": "I constantly wonder what the audience is thinking about me while I speak.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.0
    },

    # Factor 2: Low Self-Confidence
    {
        "code": "LSC1",
        "factor": "Low Self-Confidence",
        "question_text": "I lack confidence in my general ability to present thoughts publicly.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.1
    },
    {
        "code": "LSC2",
        "factor": "Low Self-Confidence",
        "question_text": "I frequently doubt my ability to deliver a coherent and engaging presentation.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.1
    },
    {
        "code": "LSC3",
        "factor": "Low Self-Confidence",
        "question_text": "I feel that almost all my classmates are naturally better speakers than me.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.0
    },
    {
        "code": "LSC4",
        "factor": "Low Self-Confidence",
        "question_text": "I routinely underestimate my own knowledge and communication capabilities.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.0
    },

    # Factor 3: Previous Negative Experiences
    {
        "code": "PNE1",
        "factor": "Previous Negative Experience",
        "question_text": "I have experienced memorable embarrassment or freeze-ups during past speeches.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.2
    },
    {
        "code": "PNE2",
        "factor": "Previous Negative Experience",
        "question_text": "I have received harsh or discouraging feedback on a presentation in the past.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.1
    },
    {
        "code": "PNE3",
        "factor": "Previous Negative Experience",
        "question_text": "I have experienced laughter, whispering, or perceived mocking while speaking.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.2
    },
    {
        "code": "PNE4",
        "factor": "Previous Negative Experience",
        "question_text": "Memories of an unpleasant past speaking encounter still linger and trigger dread.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.1
    },

    # Factor 4: Lack of Preparation
    {
        "code": "LOP1",
        "factor": "Lack of Preparation",
        "question_text": "I become anxious primarily when I feel insufficiently rehearsed or prepared.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.1
    },
    {
        "code": "LOP2",
        "factor": "Lack of Preparation",
        "question_text": "I struggle to logically structure slide decks and organize my presentation flow.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.0
    },
    {
        "code": "LOP3",
        "factor": "Lack of Preparation",
        "question_text": "I constantly worry that my mind will go blank and I will forget rehearsed lines.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.2
    },
    {
        "code": "LOP4",
        "factor": "Lack of Preparation",
        "question_text": "I find it difficult to allocate adequate time to practice and test my speeches.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.0
    },

    # Factor 5: Communication Skills
    {
        "code": "COM1",
        "factor": "Communication Skills",
        "question_text": "I find it difficult to articulate complex thoughts clearly under pressure.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.1
    },
    {
        "code": "COM2",
        "factor": "Communication Skills",
        "question_text": "I struggle with maintaining steady eye contact with different members of the room.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.0
    },
    {
        "code": "COM3",
        "factor": "Communication Skills",
        "question_text": "I find it hard to modulate my vocal pace, pitch, and projection when presenting.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.1
    },
    {
        "code": "COM4",
        "factor": "Communication Skills",
        "question_text": "I lose track of my train of thought when transitioning between talking points.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.0
    },

    # Factor 6: Physical / Physiological Symptoms
    {
        "code": "PHY1",
        "factor": "Physiological Symptoms",
        "question_text": "My heart races significantly and pounds in my chest right before speaking.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.2
    },
    {
        "code": "PHY2",
        "factor": "Physiological Symptoms",
        "question_text": "My hands, knees, or voice tremor noticeably during presentations.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.2
    },
    {
        "code": "PHY3",
        "factor": "Physiological Symptoms",
        "question_text": "I experience heavy sweating, dry mouth, or hot flashes when addressing a group.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.1
    },
    {
        "code": "PHY4",
        "factor": "Physiological Symptoms",
        "question_text": "I feel shortness of breath, throat tightness, or somatic muscular tension.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.1
    },

    # Factor 7: Social Pressure
    {
        "code": "SOC1",
        "factor": "Social Pressure",
        "question_text": "I feel immense peer pressure when presenting in front of familiar classmates.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.1
    },
    {
        "code": "SOC2",
        "factor": "Social Pressure",
        "question_text": "I continually compare my standing and social status against other presenters.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.0
    },
    {
        "code": "SOC3",
        "factor": "Social Pressure",
        "question_text": "I feel intensely uneasy under the direct authoritative gaze of professors/evaluators.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.1
    },
    {
        "code": "SOC4",
        "factor": "Social Pressure",
        "question_text": "I carry a strong fear of disappointing my team, mentors, or family.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.0
    },

    # Factor 8: Academic / Performance Pressure
    {
        "code": "ACA1",
        "factor": "Academic Pressure",
        "question_text": "Knowing a presentation is being graded multiplies my anxiety drastically.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.2
    },
    {
        "code": "ACA2",
        "factor": "Academic Pressure",
        "question_text": "I dread that poor public speaking performance will drag down my overall GPA.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.1
    },
    {
        "code": "ACA3",
        "factor": "Academic Pressure",
        "question_text": "High academic stakes make it very difficult to stay relaxed during seminar talks.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.1
    },
    {
        "code": "ACA4",
        "factor": "Academic Pressure",
        "question_text": "I fear that making a speaking error will negatively affect my academic reputation.",
        "question_type": "likert_5",
        "section": "root_cause",
        "weight": 1.0
    }
]
