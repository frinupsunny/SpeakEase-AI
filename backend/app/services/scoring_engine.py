import numpy as np
from typing import Dict, List, Any

FACTOR_KEYS = [
    "Fear of Negative Evaluation",
    "Low Self-Confidence",
    "Previous Negative Experience",
    "Lack of Preparation",
    "Communication Skills",
    "Physiological Symptoms",
    "Social Pressure",
    "Academic Pressure"
]

def calculate_statistical_scores(
    responses_dict: Dict[str, int],  # code -> likert 1-5
    questions_meta: List[Dict[str, Any]]
) -> Dict[str, Any]:
    """
    Computes rigorous statistical metrics:
    - Overall Anxiety Score (0 - 100)
    - Factor-wise normalized scores (0 - 100%)
    - Descriptive statistics: mean, median, standard deviation
    - Anxiety Level classification (Research Prototype Score)
    """
    factor_values: Dict[str, List[float]] = {f: [] for f in FACTOR_KEYS}
    exp_values: List[float] = []
    
    code_to_meta = {q["code"]: q for q in questions_meta}
    
    for code, val in responses_dict.items():
        if code not in code_to_meta:
            continue
        meta = code_to_meta[code]
        q_type = meta.get("question_type", "likert_5")
        
        # Handle inverted Likert questions (e.g. EXP2: "How comfortable are you" 5=very comfortable -> anxiety=1)
        effective_val = (6 - val) if q_type == "likert_5_inverted" else val
        weight = meta.get("weight", 1.0)
        
        section = meta.get("section")
        factor = meta.get("factor")
        
        if section == "experience":
            exp_values.append(effective_val)
        elif factor in factor_values:
            factor_values[factor].append(effective_val * weight)
            
    # Calculate factor percentages (normalized to 0 - 100%)
    # Each Likert item ranges from 1 to 5. Min = 1, Max = 5.
    factor_results = []
    factor_scores_dict = {}
    
    for factor in FACTOR_KEYS:
        vals = factor_values[factor]
        if vals:
            # Normalized score = (avg - 1) / (5 - 1) * 100
            # or with weights: (sum_weighted - sum_min) / (sum_max - sum_min) * 100
            # For straightforward percentage:
            raw_avg = np.mean(vals)
            norm_score = max(0.0, min(100.0, ((raw_avg - 1.0) / 4.0) * 100.0))
        else:
            norm_score = 0.0
            
        factor_scores_dict[factor] = round(float(norm_score), 1)
        
    # Sort factors by score descending
    sorted_factors = sorted(factor_scores_dict.items(), key=lambda x: x[1], reverse=True)
    for rank, (fname, fscore) in enumerate(sorted_factors, start=1):
        factor_results.append({
            "factor_name": fname,
            "score": fscore,
            "rank": rank
        })
        
    # Overall anxiety score calculation
    # Blend of overall experience items and weighted average of 8 root-cause factors
    all_scores = list(factor_scores_dict.values())
    stat_mean = round(float(np.mean(all_scores)), 2) if all_scores else 0.0
    stat_std = round(float(np.std(all_scores)), 2) if all_scores else 0.0
    stat_median = round(float(np.median(all_scores)), 2) if all_scores else 0.0
    
    # Weight top 3 factors slightly higher to reflect acute subjective anxiety distress
    top_3_mean = np.mean([f[1] for f in sorted_factors[:3]]) if len(sorted_factors) >= 3 else stat_mean
    exp_mean_pct = (((np.mean(exp_values) - 1.0) / 4.0) * 100.0) if exp_values else stat_mean
    
    overall_anxiety_score = round(float(0.4 * exp_mean_pct + 0.35 * top_3_mean + 0.25 * stat_mean), 1)
    overall_anxiety_score = max(0.0, min(100.0, overall_anxiety_score))
    
    # Determine anxiety level category based on research thresholds
    if overall_anxiety_score <= 20:
        anxiety_level = "Very Low"
    elif overall_anxiety_score <= 40:
        anxiety_level = "Low"
    elif overall_anxiety_score <= 60:
        anxiety_level = "Moderate"
    elif overall_anxiety_score <= 80:
        anxiety_level = "High"
    else:
        anxiety_level = "Very High"
        
    return {
        "anxiety_score": overall_anxiety_score,
        "anxiety_level": anxiety_level,
        "stat_mean": stat_mean,
        "stat_std": stat_std,
        "stat_median": stat_median,
        "factor_scores": factor_results,
        "factor_scores_dict": factor_scores_dict
    }
