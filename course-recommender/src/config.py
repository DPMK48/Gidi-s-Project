"""
Configuration module for the Course Recommender System.
Defines WAEC/NECO subjects, ATBU university courses, and grading parameters.
"""

# ── WAEC/NECO Subjects ──────────────────────────────────────────────
SUBJECTS = [
    "Mathematics",
    "English Language",
    "Physics",
    "Chemistry",
    "Biology",
    "Economics",
    "Government",
    "Literature in English",
    "Geography",
    "Agricultural Science",
    "Commerce",
    "Financial Accounting",
    "Computer Studies",
    "Further Mathematics",
    "Civic Education",
]

# ── ATBU University Courses / Programmes ────────────────────────────
COURSES = [
    "Agricultural Science and Education",
    "Agriculture",
    "Animal Production",
    "Applied Botany",
    "Applied Ecology",
    "Applied Geology",
    "Applied Zoology",
    "Architecture",
    "Automobile Engineering",
    "Automobile Technology Education",
    "Banking and Finance",
    "Biochemistry",
    "Building Technology",
    "Building Technology Education",
    "Business Education",
    "Chemical Engineering",
    "Chemistry",
    "Civil Engineering",
    "Computer And Communication Engineering",
    "Computer Science",
    "Crop Production",
    "Ecology",
    "Education and Biology",
    "Education and Chemistry",
    "Education and Computer Science",
    "Education and Integrated Science",
    "Education and Mathematics",
    "Education and Physics",
    "Education and Science",
    "Electrical / Electronics Education",
    "Electrical / Electronics Engineering",
    "Environmental Management Technology",
    "Estate Management",
    "Geophysics",
    "Industrial Chemistry",
    "Industrial Design",
    "Information Technology",
    "Library and Information Science",
    "Management Technology",
    "Mathematics",
    "Mechanical Engineering",
    "Mechanical and Production Engineering",
    "Mechatronics And System Engineering",
    "Medicine and Surgery",
    "Metalwork Technology Education",
    "Microbiology",
    "Petrochemical Engineering",
    "Petroleum Engineering",
    "Physics and Applied Physics",
    "Quantity Surveying",
    "Secretarial Education",
    "Surveying and Geo-Informatics",
    "Urban and Regional Planning",
    "Woodwork Technology Education",
]

# ── WAEC Grade Boundaries ──────────────────────────────────────────
GRADE_BOUNDARIES = {
    "A1": (75, 100),
    "B2": (70, 74),
    "B3": (65, 69),
    "C4": (60, 64),
    "C5": (55, 59),
    "C6": (50, 54),
    "D7": (45, 49),
    "E8": (40, 44),
    "F9": (0, 39),
}


def score_to_grade(score: int) -> str:
    """Convert a numerical score (0-100) to its WAEC grade equivalent."""
    for grade, (low, high) in GRADE_BOUNDARIES.items():
        if low <= score <= high:
            return grade
    return "F9"


def grade_to_description(grade: str) -> str:
    """Get a human-readable description for a WAEC grade."""
    descriptions = {
        "A1": "Excellent", "B2": "Very Good", "B3": "Good",
        "C4": "Credit",   "C5": "Credit",    "C6": "Credit",
        "D7": "Pass",     "E8": "Pass",      "F9": "Fail",
    }
    return descriptions.get(grade, "Unknown")
