"""
Recommendation Module.
Combines the rule engine (eligibility) and the ML model (probability ranking)
to produce ranked course recommendations.
"""
import os
import joblib
import numpy as np
import pandas as pd
from src.config import SUBJECTS, COURSES
from src.rules import check_eligibility, get_eligible_courses

BASE_DIR  = os.path.dirname(os.path.dirname(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "models")


def load_artifacts():
    """Load trained model, scaler, and label encoder."""
    return (
        joblib.load(os.path.join(MODEL_DIR, "model.pkl")),
        joblib.load(os.path.join(MODEL_DIR, "scaler.pkl")),
        joblib.load(os.path.join(MODEL_DIR, "label_encoder.pkl")),
    )


def recommend(student_scores: dict, top_n: int = 3) -> dict:
    """
    Generate course recommendations for a student.

    Pipeline:
        1. Rule-based eligibility check
        2. Random Forest probability scores
        3. Filter to eligible courses, rank by probability

    Args:
        student_scores: {subject: score} with 0-100 scores.
        top_n: Number of top recommendations.

    Returns:
        dict with recommendations, all_ranked, probabilities, eligibility info.
    """
    model, scaler, le = load_artifacts()

    # Step 1 — eligibility
    eligibility = check_eligibility(student_scores)
    eligible = get_eligible_courses(student_scores)

    # Step 2 — ML probabilities
    df_vec = pd.DataFrame([{s: student_scores.get(s, 0) for s in SUBJECTS}])
    probs = model.predict_proba(scaler.transform(df_vec))[0]
    course_probs = dict(zip(le.classes_, probs))

    # Step 3 — combine: eligible first, sorted by probability
    eligible_ranked = sorted(
        [{"course": c, "probability": course_probs.get(c, 0), "eligible": True}
         for c in eligible],
        key=lambda x: x["probability"], reverse=True,
    )
    ineligible_ranked = sorted(
        [{"course": c, "probability": course_probs.get(c, 0), "eligible": False}
         for c in COURSES if c not in eligible],
        key=lambda x: x["probability"], reverse=True,
    )

    all_ranked = eligible_ranked + ineligible_ranked
    for i, r in enumerate(all_ranked):
        r["rank"] = i + 1

    top_recs = eligible_ranked[:top_n]
    for i, r in enumerate(top_recs):
        r["rank"] = i + 1

    return {
        "recommendations": top_recs,
        "all_ranked": all_ranked,
        "all_probabilities": course_probs,
        "eligibility": eligibility,
        "eligible_courses": eligible,
        "n_eligible": len(eligible),
    }
