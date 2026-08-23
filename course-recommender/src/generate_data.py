"""
Synthetic Training Data Generator for ATBU Courses.
Generates realistic student score profiles with course labels
using score distributions that reflect subject relevance per course.
"""
import numpy as np
import pandas as pd
import os
from src.config import SUBJECTS, COURSES
from src.rules import ELIGIBILITY_RULES

# ── Base Course Profiles ────────────────────────────────────────────
COURSE_PROFILES = {
    # Engineering & Tech
    "Automobile Engineering": {"key": ["Mathematics", "Physics", "Chemistry", "Further Mathematics"], "secondary": ["English Language", "Computer Studies"]},
    "Chemical Engineering": {"key": ["Mathematics", "Chemistry", "Physics", "Further Mathematics"], "secondary": ["English Language"]},
    "Civil Engineering": {"key": ["Mathematics", "Physics", "Chemistry", "Further Mathematics"], "secondary": ["English Language", "Geography"]},
    "Computer And Communication Engineering": {"key": ["Mathematics", "Physics", "Computer Studies", "Further Mathematics"], "secondary": ["English Language"]},
    "Computer Science": {"key": ["Mathematics", "Computer Studies", "Further Mathematics", "Physics"], "secondary": ["English Language", "Chemistry"]},
    "Electrical / Electronics Engineering": {"key": ["Mathematics", "Physics", "Further Mathematics", "Computer Studies"], "secondary": ["English Language", "Chemistry"]},
    "Information Technology": {"key": ["Mathematics", "Computer Studies", "Physics"], "secondary": ["English Language", "Civic Education"]},
    "Mechanical Engineering": {"key": ["Mathematics", "Physics", "Chemistry", "Further Mathematics"], "secondary": ["English Language", "Computer Studies"]},
    "Mechanical and Production Engineering": {"key": ["Mathematics", "Physics", "Chemistry", "Further Mathematics"], "secondary": ["English Language"]},
    "Mechatronics And System Engineering": {"key": ["Mathematics", "Physics", "Further Mathematics", "Computer Studies"], "secondary": ["English Language"]},
    "Petrochemical Engineering": {"key": ["Mathematics", "Chemistry", "Physics", "Further Mathematics"], "secondary": ["English Language"]},
    "Petroleum Engineering": {"key": ["Mathematics", "Physics", "Chemistry", "Further Mathematics"], "secondary": ["English Language"]},

    # Life & Biological Sciences / Medicine
    "Agricultural Science and Education": {"key": ["Agricultural Science", "Biology", "Chemistry"], "secondary": ["Mathematics", "English Language"]},
    "Agriculture": {"key": ["Biology", "Agricultural Science", "Chemistry"], "secondary": ["Mathematics", "English Language"]},
    "Animal Production": {"key": ["Agricultural Science", "Biology", "Chemistry"], "secondary": ["Mathematics", "English Language"]},
    "Applied Botany": {"key": ["Biology", "Chemistry", "Agricultural Science"], "secondary": ["Mathematics", "English Language"]},
    "Applied Ecology": {"key": ["Biology", "Chemistry", "Geography"], "secondary": ["Mathematics", "English Language"]},
    "Applied Zoology": {"key": ["Biology", "Chemistry", "Physics"], "secondary": ["Mathematics", "English Language"]},
    "Biochemistry": {"key": ["Chemistry", "Biology", "Mathematics"], "secondary": ["Physics", "English Language"]},
    "Crop Production": {"key": ["Agricultural Science", "Biology", "Chemistry"], "secondary": ["Mathematics", "English Language"]},
    "Ecology": {"key": ["Biology", "Chemistry", "Geography"], "secondary": ["Mathematics", "English Language"]},
    "Medicine and Surgery": {"key": ["Biology", "Chemistry", "Physics", "English Language", "Mathematics"], "secondary": ["Civic Education"]},
    "Microbiology": {"key": ["Biology", "Chemistry", "Agricultural Science"], "secondary": ["Physics", "English Language"]},

    # Physical Sciences
    "Applied Geology": {"key": ["Mathematics", "Physics", "Chemistry", "Geography"], "secondary": ["English Language"]},
    "Chemistry": {"key": ["Chemistry", "Mathematics", "Physics"], "secondary": ["English Language"]},
    "Geophysics": {"key": ["Mathematics", "Physics", "Chemistry"], "secondary": ["English Language"]},
    "Industrial Chemistry": {"key": ["Chemistry", "Mathematics", "Physics"], "secondary": ["English Language"]},
    "Mathematics": {"key": ["Mathematics", "Further Mathematics", "Physics"], "secondary": ["English Language"]},
    "Physics and Applied Physics": {"key": ["Physics", "Mathematics", "Further Mathematics"], "secondary": ["Chemistry", "English Language"]},

    # Environmental Sciences
    "Architecture": {"key": ["Mathematics", "Physics", "Geography"], "secondary": ["English Language", "Computer Studies"]},
    "Building Technology": {"key": ["Mathematics", "Physics", "Chemistry"], "secondary": ["English Language"]},
    "Environmental Management Technology": {"key": ["Geography", "Biology", "Chemistry"], "secondary": ["Mathematics", "English Language"]},
    "Estate Management": {"key": ["Mathematics", "Economics", "Geography"], "secondary": ["English Language", "Commerce"]},
    "Industrial Design": {"key": ["Mathematics", "Physics", "Computer Studies"], "secondary": ["English Language"]},
    "Quantity Surveying": {"key": ["Mathematics", "Physics", "Financial Accounting"], "secondary": ["English Language", "Economics"]},
    "Surveying and Geo-Informatics": {"key": ["Mathematics", "Physics", "Geography"], "secondary": ["English Language"]},
    "Urban and Regional Planning": {"key": ["Geography", "Mathematics", "Economics"], "secondary": ["English Language"]},

    # Management & Commercial
    "Banking and Finance": {"key": ["Mathematics", "Financial Accounting", "Economics", "Commerce"], "secondary": ["English Language"]},
    "Management Technology": {"key": ["Mathematics", "Economics", "Commerce"], "secondary": ["English Language", "Financial Accounting"]},

    # Education Courses
    "Automobile Technology Education": {"key": ["Mathematics", "Physics", "Computer Studies"], "secondary": ["English Language"]},
    "Building Technology Education": {"key": ["Mathematics", "Physics", "Chemistry"], "secondary": ["English Language"]},
    "Business Education": {"key": ["Commerce", "Economics", "Mathematics"], "secondary": ["English Language", "Financial Accounting"]},
    "Education and Biology": {"key": ["Biology", "Chemistry", "English Language"], "secondary": ["Mathematics"]},
    "Education and Chemistry": {"key": ["Chemistry", "Physics", "English Language"], "secondary": ["Mathematics"]},
    "Education and Computer Science": {"key": ["Computer Studies", "Mathematics", "English Language"], "secondary": ["Physics"]},
    "Education and Integrated Science": {"key": ["Biology", "Chemistry", "Physics"], "secondary": ["Mathematics", "English Language"]},
    "Education and Mathematics": {"key": ["Mathematics", "Further Mathematics", "English Language"], "secondary": ["Physics"]},
    "Education and Physics": {"key": ["Physics", "Mathematics", "English Language"], "secondary": ["Chemistry"]},
    "Education and Science": {"key": ["Biology", "Chemistry", "Mathematics"], "secondary": ["English Language"]},
    "Electrical / Electronics Education": {"key": ["Mathematics", "Physics", "Computer Studies"], "secondary": ["English Language"]},
    "Library and Information Science": {"key": ["English Language", "Computer Studies", "Government"], "secondary": ["Mathematics"]},
    "Metalwork Technology Education": {"key": ["Mathematics", "Physics"], "secondary": ["English Language"]},
    "Secretarial Education": {"key": ["English Language", "Commerce", "Financial Accounting"], "secondary": ["Mathematics"]},
    "Woodwork Technology Education": {"key": ["Mathematics", "Physics"], "secondary": ["English Language"]},
}

# Score distribution parameters
KEY_SCORE       = {"mean_range": (68, 82), "std": 10}
SECONDARY_SCORE = {"mean_range": (52, 62), "std": 12}
OTHER_SCORE     = {"mean_range": (30, 50), "std": 15}


def _get_profile_for_course(course: str) -> dict:
    """Get profile for course, with auto-fallback to eligibility rules."""
    if course in COURSE_PROFILES:
        return COURSE_PROFILES[course]
    reqs = ELIGIBILITY_RULES.get(course, {"Mathematics": 50, "English Language": 40})
    return {"key": list(reqs.keys()), "secondary": ["English Language", "Mathematics"]}


def _generate_student(course: str, rng: np.random.Generator) -> dict:
    """Generate one student's score profile for a given course."""
    profile = _get_profile_for_course(course)
    key_subj = profile["key"]
    sec_subj = profile.get("secondary", [])

    scores = {}
    for subject in SUBJECTS:
        if subject in key_subj:
            mean = rng.uniform(*KEY_SCORE["mean_range"])
            score = rng.normal(mean, KEY_SCORE["std"])
        elif subject in sec_subj:
            mean = rng.uniform(*SECONDARY_SCORE["mean_range"])
            score = rng.normal(mean, SECONDARY_SCORE["std"])
        else:
            mean = rng.uniform(*OTHER_SCORE["mean_range"])
            score = rng.normal(mean, OTHER_SCORE["std"])
        scores[subject] = int(np.clip(round(score), 0, 100))

    scores["Recommended Course"] = course
    return scores


def generate_dataset(n_per_course: int = 100, seed: int = 42) -> pd.DataFrame:
    """
    Generate a full synthetic dataset for all ATBU courses.

    Args:
        n_per_course: Records per course (54 courses × n_per_course).
        seed: Random seed for reproducibility.

    Returns:
        Shuffled DataFrame with subject scores and course labels.
    """
    rng = np.random.default_rng(seed)
    records = [_generate_student(c, rng) for c in COURSES for _ in range(n_per_course)]
    df = pd.DataFrame(records)
    return df.sample(frac=1, random_state=seed).reset_index(drop=True)


def save_dataset(df: pd.DataFrame, filepath: str = None):
    """Save dataset to CSV."""
    if filepath is None:
        filepath = os.path.join(os.path.dirname(__file__), "..", "data", "students.csv")
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    df.to_csv(filepath, index=False)
    print(f"✅ Dataset saved to {filepath}  ({df.shape[0]} rows, {df.shape[1]} cols)")
    print(f"   Total ATBU Courses: {df['Recommended Course'].nunique()}")


if __name__ == "__main__":
    df = generate_dataset()
    save_dataset(df)
