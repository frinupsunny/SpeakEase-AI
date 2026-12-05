import re
from typing import List, Dict, Any

# Root cause keywords and semantic lexicons for NLP thematic extraction
THEME_LEXICON = {
    "Fear of Negative Evaluation": [
        "judge", "judged", "judging", "laugh", "laughing", "mock", "criticism", 
        "criticize", "mistake", "mistakes", "embarrass", "embarrassed", "embarrassment", 
        "look foolish", "look stupid", "stupid", "opinion", "scrutiny", "evaluate"
    ],
    "Low Self-Confidence": [
        "not good enough", "confidence", "unconfident", "doubt", "shy", "inferior", 
        "insecure", "impostor", "fail", "failure", "cannot speak", "hesitant", "scared", "underestimate"
    ],
    "Previous Negative Experience": [
        "past", "trauma", "blanked", "froze", "froze up", "laughed at", "bad experience", 
        "last time", "once before", "high school", "terrible", "history", "happened before"
    ],
    "Lack of Preparation": [
        "prepare", "preparation", "unprepared", "forget", "blank", "slides", "notes", 
        "structure", "organization", "rehearsal", "practice time", "outline"
    ],
    "Communication Skills": [
        "stutter", "stammer", "words", "articulate", "voice", "eye contact", "accent", 
        "vocabulary", "lost thoughts", "monotone", "mumble", "clarity", "flow"
    ],
    "Physiological Symptoms": [
        "heart", "racing", "tremble", "shaking", "sweat", "sweating", "dry mouth", 
        "breath", "breathless", "choke", "stomach", "nausea", "dizzy", "panic", "adrenaline"
    ],
    "Social Pressure": [
        "peers", "classmates", "everyone", "crowd", "audience", "people watching", 
        "staring", "eyes on me", "attention", "pressure", "spotlight", "group"
    ],
    "Academic Pressure": [
        "grade", "grades", "marks", "gpa", "professor", "fail course", "assignment", 
        "rubric", "presentation score", "academic standing", "fail class"
    ]
}

def analyze_reflection_text(text: str) -> List[Dict[str, Any]]:
    """
    Analyzes student self-reflection text to identify underlying emotional & cognitive themes.
    Outputs factor match, confidence score, and extracted signal excerpt.
    """
    if not text or len(text.strip()) < 5:
        return []
    
    clean_text = text.lower()
    themes: List[Dict[str, Any]] = []
    
    for factor, keywords in THEME_LEXICON.items():
        matched_words = []
        for kw in keywords:
            if re.search(r'\b' + re.escape(kw) + r'\b', clean_text):
                matched_words.append(kw)
        
        if matched_words:
            # Confidence based on density of thematic cues and length
            base_confidence = min(0.95, 0.65 + (len(matched_words) * 0.12))
            themes.append({
                "factor": factor,
                "confidence": round(float(base_confidence), 2),
                "matched_cues": matched_words,
                "excerpt": f"Detected thematic markers: {', '.join(matched_words[:3])}"
            })
            
    # Sort themes by confidence descending
    themes.sort(key=lambda x: x["confidence"], reverse=True)
    return themes[:4]
