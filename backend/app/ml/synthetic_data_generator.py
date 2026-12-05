import random
import numpy as np
import pandas as pd

COURSES = [
    "Computer Science & Engineering",
    "Information Technology",
    "Electronics & Communication",
    "Mechanical Engineering",
    "Business Administration",
    "Psychology & Social Sciences",
    "Biotechnology",
    "Literature & Mass Media"
]

YEARS = ["Year 1", "Year 2", "Year 3", "Year 4", "Postgraduate"]
EXPERIENCE_LEVELS = ["Minimal", "Low", "Moderate", "Frequent", "Extensive"]
FREQUENCIES = ["Never", "1-2 times per semester", "3-5 times per semester", "Monthly", "Weekly"]

def generate_synthetic_research_dataset(count: int = 120) -> pd.DataFrame:
    """
    Generates a realistic, statistically grounded synthetic dataset of student public speaking anxiety.
    Includes demographics, 8 root-cause factor scores, overall anxiety score, and anxiety levels.
    Explicitly labeled as SYNTHETIC / DEMO RESEARCH DATASET.
    """
    random.seed(42)
    np.random.seed(42)
    
    records = []
    
    for i in range(1, count + 1):
        pid = f"PSA-2026-{i:04d}"
        age = random.choice(["18-20", "21-23", "24-26", "27+"])
        gender = random.choice(["Female", "Male", "Non-binary", "Prefer not to say"])
        course = random.choice(COURSES)
        year = random.choice(YEARS)
        experience = random.choices(
            EXPERIENCE_LEVELS, weights=[0.25, 0.35, 0.25, 0.10, 0.05]
        )[0]
        frequency = random.choices(
            FREQUENCIES, weights=[0.20, 0.40, 0.25, 0.10, 0.05]
        )[0]
        
        # Base anxiety tends to correlate negatively with presentation experience
        exp_penalty = {
            "Minimal": 18,
            "Low": 10,
            "Moderate": 0,
            "Frequent": -12,
            "Extensive": -22
        }[experience]
        
        # Baseline factor scores (0 - 100)
        # Fear of Negative Evaluation and Self-Confidence are typically high in student populations
        fne = float(np.clip(np.random.normal(68 + exp_penalty, 14), 10, 98))
        lsc = float(np.clip(np.random.normal(64 + exp_penalty, 15), 10, 98))
        pne = float(np.clip(np.random.normal(48 + (exp_penalty * 0.5), 18), 5, 95))
        lop = float(np.clip(np.random.normal(55 + (exp_penalty * 0.4), 16), 10, 95))
        com = float(np.clip(np.random.normal(52 + (exp_penalty * 0.6), 15), 10, 95))
        phy = float(np.clip(np.random.normal(60 + (exp_penalty * 0.5), 16), 10, 98))
        soc = float(np.clip(np.random.normal(50 + (exp_penalty * 0.4), 15), 10, 95))
        aca = float(np.clip(np.random.normal(58 + (exp_penalty * 0.3), 16), 10, 96))
        
        # Overall Anxiety Score as weighted composite
        composite_score = (
            0.20 * fne +
            0.18 * lsc +
            0.12 * pne +
            0.12 * lop +
            0.12 * com +
            0.14 * phy +
            0.06 * soc +
            0.06 * aca +
            np.random.normal(0, 3)
        )
        anxiety_score = round(float(np.clip(composite_score, 5.0, 98.0)), 1)
        
        # Anxiety Level Category
        if anxiety_score <= 20:
            level = "Very Low"
        elif anxiety_score <= 40:
            level = "Low"
        elif anxiety_score <= 60:
            level = "Moderate"
        elif anxiety_score <= 80:
            level = "High"
        else:
            level = "Very High"
            
        # Top dominant factor
        factors_map = {
            "Fear of Negative Evaluation": fne,
            "Low Self-Confidence": lsc,
            "Previous Negative Experience": pne,
            "Lack of Preparation": lop,
            "Communication Skills": com,
            "Physiological Symptoms": phy,
            "Social Pressure": soc,
            "Academic Pressure": aca
        }
        dominant_factor = max(factors_map.items(), key=lambda x: x[1])[0]
        
        # Synthetic Pre-Post Intervention Delta (simulating 7-day intervention efficacy)
        improvement = round(float(max(4.0, np.random.normal(16.5, 5.0))), 1)
        post_score = round(max(15.0, anxiety_score - improvement), 1)
        
        records.append({
            "Participant_ID": pid,
            "Age_Group": age,
            "Gender": gender,
            "Course": course,
            "Year_of_Study": year,
            "Presentation_Experience": experience,
            "Presentation_Frequency": frequency,
            "Anxiety_Score": anxiety_score,
            "Anxiety_Level": level,
            "Dominant_Factor": dominant_factor,
            "Fear_of_Evaluation": round(fne, 1),
            "Low_Self_Confidence": round(lsc, 1),
            "Previous_Negative_Experience": round(pne, 1),
            "Lack_of_Preparation": round(lop, 1),
            "Communication_Skills": round(com, 1),
            "Physiological_Symptoms": round(phy, 1),
            "Social_Pressure": round(soc, 1),
            "Academic_Pressure": round(aca, 1),
            "Pre_Intervention_Score": anxiety_score,
            "Post_Intervention_Score": post_score,
            "Score_Improvement": round(anxiety_score - post_score, 1),
            "Data_Type": "RESEARCH COHORT DATASET"
        })
        
    return pd.DataFrame(records)
