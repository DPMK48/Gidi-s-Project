"""
Model Training Module.
Trains a Random Forest classifier with optional GridSearchCV tuning,
evaluates performance, saves model artifacts and result plots.
"""
import os
import json
import joblib
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV
from sklearn.metrics import (
    accuracy_score, classification_report, confusion_matrix,
)
from src.preprocess import preprocess_data
from src.generate_data import generate_dataset, save_dataset
from src.config import SUBJECTS

# ── Paths ───────────────────────────────────────────────────────────
BASE_DIR    = os.path.dirname(os.path.dirname(__file__))
MODEL_DIR   = os.path.join(BASE_DIR, "models")
DATA_DIR    = os.path.join(BASE_DIR, "data")
RESULTS_DIR = os.path.join(BASE_DIR, "results")


def ensure_data_exists() -> str:
    """Generate synthetic data if it doesn't exist yet."""
    path = os.path.join(DATA_DIR, "students.csv")
    if not os.path.exists(path):
        print("📊 Generating synthetic training data …")
        save_dataset(generate_dataset(n_per_course=200), path)
    return path


def train_model(data_path: str = None, tune: bool = True) -> dict:
    """
    Train a Random Forest, evaluate it, and save all artifacts.

    Args:
        data_path: Path to CSV (auto-generates if None).
        tune: Use GridSearchCV when True.

    Returns:
        dict with model, metrics, and paths.
    """
    if data_path is None:
        data_path = ensure_data_exists()

    print("🔄 Preprocessing data …")
    data = preprocess_data(data_path)
    X_train, X_test = data["X_train"], data["X_test"]
    y_train, y_test = data["y_train"], data["y_test"]
    le, scaler = data["label_encoder"], data["scaler"]

    # ── Train ───────────────────────────────────────────────────────
    if tune:
        print("🔧 GridSearchCV hyperparameter tuning …")
        param_grid = {
            "n_estimators": [100, 200, 300],
            "max_depth": [10, 20, None],
            "min_samples_split": [2, 5],
            "min_samples_leaf": [1, 2],
            "max_features": ["sqrt", "log2"],
        }
        gs = GridSearchCV(
            RandomForestClassifier(random_state=42, n_jobs=-1),
            param_grid, cv=5, scoring="accuracy", n_jobs=-1, verbose=1,
        )
        gs.fit(X_train, y_train)
        model = gs.best_estimator_
        print(f"   Best params : {gs.best_params_}")
        print(f"   Best CV acc : {gs.best_score_:.4f}")
    else:
        print("🌲 Training Random Forest (defaults) …")
        model = RandomForestClassifier(
            n_estimators=200, max_depth=20, random_state=42, n_jobs=-1,
        )
        model.fit(X_train, y_train)

    # ── Evaluate ────────────────────────────────────────────────────
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    report = classification_report(y_test, y_pred, target_names=le.classes_, output_dict=True)
    report_txt = classification_report(y_test, y_pred, target_names=le.classes_)
    cm = confusion_matrix(y_test, y_pred)

    feat_imp = dict(sorted(
        zip(SUBJECTS, model.feature_importances_),
        key=lambda x: x[1], reverse=True,
    ))

    print(f"\n{'='*60}\n  MODEL EVALUATION\n{'='*60}")
    print(f"  Accuracy: {accuracy:.4f} ({accuracy*100:.1f}%)\n")
    print(report_txt)

    # ── Save artifacts ──────────────────────────────────────────────
    os.makedirs(MODEL_DIR, exist_ok=True)
    os.makedirs(RESULTS_DIR, exist_ok=True)

    joblib.dump(model, os.path.join(MODEL_DIR, "model.pkl"))
    joblib.dump(scaler, os.path.join(MODEL_DIR, "scaler.pkl"))
    joblib.dump(le, os.path.join(MODEL_DIR, "label_encoder.pkl"))

    with open(os.path.join(RESULTS_DIR, "metrics.json"), "w") as f:
        json.dump({"accuracy": accuracy, "classification_report": report,
                    "feature_importance": feat_imp}, f, indent=2, default=str)

    _plot_confusion_matrix(cm, le.classes_)
    _plot_feature_importance(feat_imp)

    print(f"\n💾 Artifacts saved to {MODEL_DIR} and {RESULTS_DIR}")
    return {"model": model, "scaler": scaler, "label_encoder": le,
            "accuracy": accuracy, "report": report, "confusion_matrix": cm,
            "feature_importance": feat_imp}


# ── Plot helpers ────────────────────────────────────────────────────
def _plot_confusion_matrix(cm, classes):
    fig, ax = plt.subplots(figsize=(12, 10))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues",
                xticklabels=classes, yticklabels=classes, ax=ax)
    ax.set_xlabel("Predicted", fontsize=12)
    ax.set_ylabel("Actual", fontsize=12)
    ax.set_title("Confusion Matrix — Random Forest", fontsize=14)
    plt.xticks(rotation=45, ha="right"); plt.yticks(rotation=0)
    plt.tight_layout()
    fig.savefig(os.path.join(RESULTS_DIR, "confusion_matrix.png"), dpi=150)
    plt.close(fig)


def _plot_feature_importance(feat_imp):
    subjects, importances = list(feat_imp.keys()), list(feat_imp.values())
    fig, ax = plt.subplots(figsize=(10, 8))
    colors = sns.color_palette("viridis", len(subjects))
    bars = ax.barh(range(len(subjects)), importances, color=colors)
    ax.set_yticks(range(len(subjects)))
    ax.set_yticklabels(subjects)
    ax.set_xlabel("Feature Importance", fontsize=12)
    ax.set_title("Subject Importance in Course Recommendation", fontsize=14)
    ax.invert_yaxis()
    for bar, imp in zip(bars, importances):
        ax.text(bar.get_width() + 0.002, bar.get_y() + bar.get_height()/2,
                f"{imp:.3f}", va="center", fontsize=9)
    plt.tight_layout()
    fig.savefig(os.path.join(RESULTS_DIR, "feature_importance.png"), dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    results = train_model(tune=True)
    print(f"\n✅ Done — Accuracy: {results['accuracy']:.4f}")
