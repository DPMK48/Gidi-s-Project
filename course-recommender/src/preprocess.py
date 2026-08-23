"""
Data Preprocessing Module.
Handles loading, cleaning, encoding, scaling, and train/test splitting.
"""
import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from src.config import SUBJECTS


def load_data(filepath: str = None) -> pd.DataFrame:
    """Load the student dataset from CSV."""
    if filepath is None:
        filepath = os.path.join(os.path.dirname(__file__), "..", "data", "students.csv")
    if not os.path.exists(filepath):
        raise FileNotFoundError(
            f"Dataset not found at {filepath}. "
            "Run generate_data.py first to create synthetic data."
        )
    return pd.read_csv(filepath)


def handle_missing(df: pd.DataFrame) -> pd.DataFrame:
    """Fill missing subject scores with 0 (student didn't take the subject)."""
    for subject in SUBJECTS:
        if subject in df.columns:
            df[subject] = df[subject].fillna(0)
    return df


def prepare_features_labels(df: pd.DataFrame):
    """Separate features (subject scores) and labels (course)."""
    return df[SUBJECTS].copy(), df["Recommended Course"].copy()


def preprocess_data(
    filepath: str = None,
    test_size: float = 0.2,
    random_state: int = 42,
) -> dict:
    """
    Full preprocessing pipeline.

    Returns dict with: X_train, X_test, y_train, y_test,
    scaler, label_encoder, feature_names.
    """
    df = handle_missing(load_data(filepath))
    X, y = prepare_features_labels(df)

    label_encoder = LabelEncoder()
    y_encoded = label_encoder.fit_transform(y)

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y_encoded,
        test_size=test_size,
        random_state=random_state,
        stratify=y_encoded,
    )

    return {
        "X_train": X_train, "X_test": X_test,
        "y_train": y_train, "y_test": y_test,
        "scaler": scaler, "label_encoder": label_encoder,
        "feature_names": SUBJECTS,
    }
