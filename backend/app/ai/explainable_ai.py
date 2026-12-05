from typing import List, Dict, Any

EXPLANATION_TEMPLATES = {
    "Fear of Negative Evaluation": {
        "rationale": "Your responses indicate high apprehension regarding audience judgment and intense concern over making mistakes or experiencing embarrassment.",
        "signals": [
            "Strong agreement with statements about worrying what audience members think",
            "Heightened anticipation of embarrassment or peer judgment",
            "Intense focus on avoiding presentation mistakes"
        ]
    },
    "Low Self-Confidence": {
        "rationale": "The system identified self-efficacy deficits where you systematically doubt your communication competence and compare your skills unfavorably against peers.",
        "signals": [
            "Consistent tendency to underestimate speaking skills and knowledge",
            "Belief that peers are innately more capable presenters",
            "Lack of belief in your ability to engage listeners"
        ]
    },
    "Previous Negative Experience": {
        "rationale": "Lingering cognitive reinforcement from past distressing or embarrassing public speaking encounters triggers anticipatory dread.",
        "signals": [
            "Memory of unpleasant feedback, laughter, or sudden freeze-ups during past speeches",
            "Conditioned fear response reactivated prior to scheduled speaking dates",
            "Self-reported association between past episodes and present avoidance"
        ]
    },
    "Lack of Preparation": {
        "rationale": "Anxiety is predominantly amplified by procedural uncertainty, difficulty organizing slide flow, and fear of memory blanks during live delivery.",
        "signals": [
            "Severe distress when rehearsal time is limited or slides are unfinished",
            "Difficulty structuring talking points into coherent narrative arcs",
            "Persistent worry that memorized lines will vanish unexpectedly"
        ]
    },
    "Communication Skills": {
        "rationale": "Under pressure, difficulties with voice modulation, rapid breathing, eye contact avoidance, or articulating thoughts clearly generate anxiety loops.",
        "signals": [
            "Reported difficulty pacing voice projection and tonal modulation",
            "Struggles maintaining visual connection with audience members",
            "Disconnection in organizing transitions between concepts"
        ]
    },
    "Physiological Symptoms": {
        "rationale": "A prominent autonomic sympathetic nervous activation (tachycardia, tremulous hands, heavy perspiration, dry throat) causes acute distress.",
        "signals": [
            "Notable palpitations or racing heartbeat prior to stepping up",
            "Physical trembling in hands, voice, or knees",
            "Somatic breathing tightness and perspiration during presentation"
        ]
    },
    "Social Pressure": {
        "rationale": "High sensitivity to peer scrutiny, perceived status comparisons, and discomfort under the evaluative gaze of professors or familiar cohorts.",
        "signals": [
            "Heightened anxiety when presenting to familiar classmates rather than strangers",
            "Comparison of social standing and perceived eloquence",
            "Reluctance to be the center of focused group attention"
        ]
    },
    "Academic Pressure": {
        "rationale": "Presentation marks directly trigger performance anxiety due to worries regarding GPA impact and professor grading criteria.",
        "signals": [
            "Anxiety spikes specifically when presentations are formally assessed for grades",
            "Dread of academic penalties or reputation loss resulting from speaking flaws",
            "High perceived stakes on classroom presentation assignments"
        ]
    }
}

def generate_explainable_insights(
    top_factors: List[Dict[str, Any]],
    nlp_themes: List[Dict[str, Any]],
    student_profile: Dict[str, Any]
) -> List[Dict[str, Any]]:
    """
    Synthesizes Explainable AI (XAI) rationale for each identified root cause factor.
    Correlates quantitative survey inputs, qualitative text cues, and context variables.
    """
    explanations = []
    
    # Map NLP themes for quick lookup
    nlp_theme_dict = {t["factor"]: t for t in nlp_themes}
    
    for factor_item in top_factors:
        fname = factor_item["factor_name"]
        score = factor_item["score"]
        rank = factor_item["rank"]
        
        tpl = EXPLANATION_TEMPLATES.get(fname, {
            "rationale": f"High response score pattern observed in {fname}.",
            "signals": [f"Elevated ratings in {fname} items."]
        })
        
        signals = list(tpl["signals"])
        
        # Add dynamic qualitative NLP signal if present
        if fname in nlp_theme_dict:
            theme_meta = nlp_theme_dict[fname]
            signals.append(f"Self-reflection text highlighted matching sentiment: '{theme_meta.get('excerpt', '')}' (confidence: {int(theme_meta.get('confidence', 0.8) * 100)}%)")
            
        # Add demographic/context nuance
        if student_profile:
            exp = student_profile.get("previous_experience", "Moderate")
            freq = student_profile.get("presentation_frequency", "")
            if exp in ["Minimal", "Low"] and fname in ["Low Self-Confidence", "Communication Skills"]:
                signals.append(f"Correlated with limited presentation exposure ({freq}, {exp} experience level).")
            if student_profile.get("year_of_study") in ["Year 3", "Year 4"] and fname == "Academic Pressure":
                signals.append("Correlated with upper-division academic workload and capstone grading pressure.")
                
        explanations.append({
            "factor_name": fname,
            "rank": rank,
            "score_percentage": score,
            "rationale": tpl["rationale"],
            "key_signals": signals
        })
        
    return explanations
