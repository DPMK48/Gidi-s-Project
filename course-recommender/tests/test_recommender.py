"""
Unit tests for the Course Recommender System.
"""
import pytest
import os
import json
import pandas as pd
from src.config import SUBJECTS, COURSES, score_to_grade
from src.rules import check_eligibility, get_eligible_courses
from src.recommend import recommend
from src.database import save_submission, get_submission_count


def test_score_to_grade():
    assert score_to_grade(85) == "A1"
    assert score_to_grade(72) == "B2"
    assert score_to_grade(67) == "B3"
    assert score_to_grade(52) == "C6"
    assert score_to_grade(30) == "F9"


def test_eligibility_computer_science():
    # Eligible profile for Computer Science
    scores = {
        "Mathematics": 70,
        "English Language": 65,
        "Physics": 60,
        "Computer Studies": 75,
    }
    eligible = get_eligible_courses(scores)
    assert "Computer Science" in eligible


def test_eligibility_ineligible():
    # Failing math score
    scores = {
        "Mathematics": 20,
        "English Language": 60,
        "Physics": 60,
    }
    eligible = get_eligible_courses(scores)
    assert "Computer Science" not in eligible
    assert "Medicine & Surgery" not in eligible


def test_recommendation_structure():
    scores = {
        "Mathematics": 80,
        "English Language": 75,
        "Physics": 70,
        "Chemistry": 65,
        "Computer Studies": 85,
    }
    res = recommend(scores, top_n=3)

    assert "recommendations" in res
    assert "all_ranked" in res
    assert "all_probabilities" in res
    assert "eligibility" in res
    assert len(res["recommendations"]) <= 3

    # Check top rec has valid fields
    top = res["recommendations"][0]
    assert "course" in top
    assert "probability" in top
    assert "eligible" in top
    assert top["eligible"] is True


def test_database_logging():
    initial_count = get_submission_count()
    test_scores = {"Mathematics": 90, "English Language": 80}
    test_recs = [{"course": "Computer Science", "probability": 0.85}]

    save_submission("Test Student", test_scores, test_recs, ["Computer Science"])
    new_count = get_submission_count()
    assert new_count == initial_count + 1
