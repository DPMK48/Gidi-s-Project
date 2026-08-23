"""
Eligibility Rule Engine.
Defines minimum subject-score requirements for each ATBU university course,
based on official Nigerian university (JAMB/WAEC) admission requirements.
"""
from src.config import COURSES

# ── Eligibility Rules ───────────────────────────────────────────────
# Format: {course: {subject: minimum_score}}
# Scores represent minimum credit-level (C6 ≈ 50) or higher thresholds.
ELIGIBILITY_RULES = {
    # ── Agriculture & Life Sciences
    "Agricultural Science and Education": {
        "Mathematics": 40, "English Language": 40,
        "Agricultural Science": 45, "Biology": 40, "Chemistry": 40,
    },
    "Agriculture": {
        "Mathematics": 40, "English Language": 40,
        "Agricultural Science": 45, "Biology": 45, "Chemistry": 40,
    },
    "Animal Production": {
        "Mathematics": 40, "English Language": 40,
        "Agricultural Science": 45, "Biology": 45, "Chemistry": 40,
    },
    "Crop Production": {
        "Mathematics": 40, "English Language": 40,
        "Agricultural Science": 45, "Biology": 45, "Chemistry": 40,
    },
    "Applied Botany": {
        "Mathematics": 40, "English Language": 40,
        "Biology": 50, "Chemistry": 45,
    },
    "Applied Ecology": {
        "Mathematics": 40, "English Language": 40,
        "Biology": 50, "Chemistry": 45, "Geography": 40,
    },
    "Applied Zoology": {
        "Mathematics": 40, "English Language": 40,
        "Biology": 50, "Chemistry": 45,
    },
    "Ecology": {
        "Mathematics": 40, "English Language": 40,
        "Biology": 50, "Chemistry": 45,
    },
    "Microbiology": {
        "Mathematics": 40, "English Language": 40,
        "Biology": 50, "Chemistry": 45,
    },
    "Biochemistry": {
        "Mathematics": 45, "English Language": 40,
        "Biology": 50, "Chemistry": 50,
    },

    # ── Medicine & Health
    "Medicine and Surgery": {
        "Mathematics": 50, "English Language": 50,
        "Physics": 50, "Chemistry": 50, "Biology": 50,
    },

    # ── Physical & Geological Sciences
    "Applied Geology": {
        "Mathematics": 45, "English Language": 40,
        "Physics": 45, "Chemistry": 45, "Geography": 40,
    },
    "Geophysics": {
        "Mathematics": 50, "English Language": 40,
        "Physics": 50, "Chemistry": 45,
    },
    "Chemistry": {
        "Mathematics": 45, "English Language": 40,
        "Chemistry": 50, "Physics": 45,
    },
    "Industrial Chemistry": {
        "Mathematics": 45, "English Language": 40,
        "Chemistry": 50, "Physics": 45,
    },
    "Mathematics": {
        "Mathematics": 55, "English Language": 40,
        "Physics": 45,
    },
    "Physics and Applied Physics": {
        "Mathematics": 50, "English Language": 40,
        "Physics": 55, "Chemistry": 45,
    },

    # ── Computing & Information Technology
    "Computer Science": {
        "Mathematics": 50, "English Language": 40,
        "Physics": 45, "Computer Studies": 40,
    },
    "Information Technology": {
        "Mathematics": 50, "English Language": 40,
        "Physics": 40, "Computer Studies": 45,
    },

    # ── Engineering & Tech
    "Automobile Engineering": {
        "Mathematics": 50, "English Language": 40,
        "Physics": 50, "Chemistry": 45,
    },
    "Chemical Engineering": {
        "Mathematics": 50, "English Language": 40,
        "Physics": 50, "Chemistry": 50,
    },
    "Civil Engineering": {
        "Mathematics": 50, "English Language": 40,
        "Physics": 50, "Chemistry": 45,
    },
    "Computer And Communication Engineering": {
        "Mathematics": 50, "English Language": 40,
        "Physics": 50, "Computer Studies": 45,
    },
    "Electrical / Electronics Engineering": {
        "Mathematics": 50, "English Language": 40,
        "Physics": 50, "Chemistry": 45,
    },
    "Mechanical Engineering": {
        "Mathematics": 50, "English Language": 40,
        "Physics": 50, "Chemistry": 45,
    },
    "Mechanical and Production Engineering": {
        "Mathematics": 50, "English Language": 40,
        "Physics": 50, "Chemistry": 45,
    },
    "Mechatronics And System Engineering": {
        "Mathematics": 50, "English Language": 40,
        "Physics": 50, "Further Mathematics": 45,
    },
    "Petrochemical Engineering": {
        "Mathematics": 50, "English Language": 40,
        "Physics": 50, "Chemistry": 50,
    },
    "Petroleum Engineering": {
        "Mathematics": 50, "English Language": 40,
        "Physics": 50, "Chemistry": 50,
    },

    # ── Environmental Sciences & Built Environment
    "Architecture": {
        "Mathematics": 50, "English Language": 40,
        "Physics": 45, "Geography": 40,
    },
    "Building Technology": {
        "Mathematics": 50, "English Language": 40,
        "Physics": 45, "Chemistry": 40,
    },
    "Environmental Management Technology": {
        "Mathematics": 45, "English Language": 40,
        "Biology": 40, "Geography": 45,
    },
    "Estate Management": {
        "Mathematics": 45, "English Language": 40,
        "Economics": 45, "Geography": 40,
    },
    "Industrial Design": {
        "Mathematics": 45, "English Language": 40,
        "Physics": 40,
    },
    "Quantity Surveying": {
        "Mathematics": 50, "English Language": 40,
        "Physics": 45, "Financial Accounting": 40,
    },
    "Surveying and Geo-Informatics": {
        "Mathematics": 50, "English Language": 40,
        "Physics": 45, "Geography": 45,
    },
    "Urban and Regional Planning": {
        "Mathematics": 45, "English Language": 40,
        "Geography": 50, "Economics": 40,
    },

    # ── Management & Social Sciences
    "Banking and Finance": {
        "Mathematics": 50, "English Language": 40,
        "Financial Accounting": 45, "Economics": 45,
    },
    "Management Technology": {
        "Mathematics": 50, "English Language": 40,
        "Economics": 45, "Commerce": 40,
    },

    # ── Education Courses
    "Automobile Technology Education": {
        "Mathematics": 40, "English Language": 40, "Physics": 40,
    },
    "Building Technology Education": {
        "Mathematics": 40, "English Language": 40, "Physics": 40,
    },
    "Business Education": {
        "Mathematics": 40, "English Language": 40, "Commerce": 45, "Economics": 40,
    },
    "Education and Biology": {
        "Mathematics": 40, "English Language": 40, "Biology": 45,
    },
    "Education and Chemistry": {
        "Mathematics": 40, "English Language": 40, "Chemistry": 45,
    },
    "Education and Computer Science": {
        "Mathematics": 45, "English Language": 40, "Computer Studies": 45,
    },
    "Education and Integrated Science": {
        "Mathematics": 40, "English Language": 40, "Biology": 40, "Chemistry": 40,
    },
    "Education and Mathematics": {
        "Mathematics": 50, "English Language": 40,
    },
    "Education and Physics": {
        "Mathematics": 45, "English Language": 40, "Physics": 45,
    },
    "Education and Science": {
        "Mathematics": 40, "English Language": 40, "Biology": 40,
    },
    "Electrical / Electronics Education": {
        "Mathematics": 40, "English Language": 40, "Physics": 40,
    },
    "Library and Information Science": {
        "Mathematics": 40, "English Language": 45, "Computer Studies": 40,
    },
    "Metalwork Technology Education": {
        "Mathematics": 40, "English Language": 40, "Physics": 40,
    },
    "Secretarial Education": {
        "Mathematics": 40, "English Language": 45, "Commerce": 40,
    },
    "Woodwork Technology Education": {
        "Mathematics": 40, "English Language": 40, "Physics": 40,
    },
}


def check_eligibility(student_scores: dict) -> dict:
    """
    Check which courses a student is eligible for.

    Args:
        student_scores: {subject_name: score} with scores in 0-100.

    Returns:
        {course: {"eligible": bool, "met": [...], "unmet": [...], "requirements": {...}}}
    """
    results = {}
    for course in COURSES:
        requirements = ELIGIBILITY_RULES.get(
            course,
            {"Mathematics": 40, "English Language": 40}
        )
        met, unmet = [], []
        for subject, min_score in requirements.items():
            actual = student_scores.get(subject, 0)
            entry = {"subject": subject, "required": min_score, "actual": actual}
            if actual >= min_score:
                met.append(entry)
            else:
                entry["deficit"] = min_score - actual
                unmet.append(entry)
        results[course] = {
            "eligible": len(unmet) == 0,
            "met": met,
            "unmet": unmet,
            "requirements": requirements,
        }
    return results


def get_eligible_courses(student_scores: dict) -> list:
    """Return list of course names the student is eligible for."""
    results = check_eligibility(student_scores)
    return [c for c, info in results.items() if info["eligible"]]
