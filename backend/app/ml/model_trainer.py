import numpy as np
import pandas as pd
from typing import Dict, List, Any
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score

FEATURE_COLS = [
    "Fear_of_Evaluation",
    "Low_Self_Confidence",
    "Previous_Negative_Experience",
    "Lack_of_Preparation",
    "Communication_Skills",
    "Physiological_Symptoms",
    "Social_Pressure",
    "Academic_Pressure"
]

def train_and_evaluate_models(df: pd.DataFrame = None) -> List[Dict[str, Any]]:
    """
    Trains multiple classifier models to predict anxiety risk categories (High/Very High vs Low/Moderate).
    Outputs comparative benchmarks for Logistic Regression, Random Forest, and Gradient Boosting.
    """
    if df is None:
        from backend.app.ml.synthetic_data_generator import generate_synthetic_research_dataset
        df = generate_synthetic_research_dataset(count=200)
        
    X = df[FEATURE_COLS]
    # Binary classification target: High Risk (High or Very High) vs Low/Moderate Risk
    y = df["Anxiety_Level"].apply(lambda lvl: 1 if lvl in ["High", "Very High"] else 0)
    
    if len(np.unique(y)) < 2:
        return []
        
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
    
    models = {
        "Logistic Regression": LogisticRegression(max_iter=500, random_state=42),
        "Random Forest": RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42),
        "Gradient Boosting (XGBoost baseline)": GradientBoostingClassifier(n_estimators=100, learning_rate=0.1, max_depth=3, random_state=42)
    }
    
    results = []
    
    for name, model in models.items():
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        y_prob = model.predict_proba(X_test)[:, 1] if hasattr(model, "predict_proba") else None
        
        acc = round(float(accuracy_score(y_test, y_pred)), 3)
        prec = round(float(precision_score(y_test, y_pred, zero_division=0)), 3)
        rec = round(float(recall_score(y_test, y_pred, zero_division=0)), 3)
        f1 = round(float(f1_score(y_test, y_pred, zero_division=0)), 3)
        
        roc_auc = round(float(roc_auc_score(y_test, y_prob)), 3) if y_prob is not None else 0.0
        
        # Extract feature importances if available
        feature_importance = {}
        if hasattr(model, "feature_importances_"):
            importances = model.feature_importances_
            feature_importance = {col: round(float(imp), 3) for col, imp in zip(FEATURE_COLS, importances)}
        elif hasattr(model, "coef_"):
            coeffs = np.abs(model.coef_[0])
            norm_coeffs = coeffs / np.sum(coeffs)
            feature_importance = {col: round(float(imp), 3) for col, imp in zip(FEATURE_COLS, norm_coeffs)}
            
        results.append({
            "model_name": name,
            "accuracy": acc,
            "precision": prec,
            "recall": rec,
            "f1_score": f1,
            "roc_auc": roc_auc,
            "feature_importance": feature_importance,
            "data_source": "Evaluated on Synthetic Benchmark Research Dataset (n=200)"
        })
        
    return results
