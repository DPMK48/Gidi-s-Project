# 🎓 Course Recommender System

**Design and Implementation of a Recommender Model for Course Selection for Secondary School Students**

An ML-powered recommender system that suggests university courses/programmes to Nigerian secondary school students based on their WAEC/NECO subject scores.

## Architecture

| Module | Description |
|---|---|
| **Data Layer** | Synthetic dataset of 2,000 student records (15 WAEC subjects × 10 courses) |
| **Rule Engine** | Eligibility filter with per-course subject requirements |
| **ML Engine** | Random Forest classifier with GridSearchCV tuning |
| **Recommendation Module** | Combines rules + ML probabilities → top 3 ranked courses |
| **Interface** | Streamlit web UI with interactive charts |
| **Storage** | SQLite database for submission persistence |

## Quick Start

```bash
# 1. Create virtual environment
python -m venv venv
source venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Train the model (auto-generates synthetic data)
python -m src.train_model

# 4. Launch the app
streamlit run app.py
```

## Project Structure

```
course-recommender/
├── data/               # Generated dataset + SQLite DB
├── models/             # Trained model, scaler, label encoder (.pkl)
├── results/            # Metrics JSON, confusion matrix, feature importance
├── src/
│   ├── config.py       # Subjects, courses, grading config
│   ├── rules.py        # Eligibility rule engine
│   ├── generate_data.py# Synthetic data generator
│   ├── preprocess.py   # Cleaning, encoding, scaling, splitting
│   ├── train_model.py  # RF training + evaluation
│   ├── recommend.py    # Combined recommendation pipeline
│   └── database.py     # SQLite persistence
├── app.py              # Streamlit entrypoint
├── requirements.txt
└── README.md
```

## Subjects (WAEC/NECO)

Mathematics, English Language, Physics, Chemistry, Biology, Economics,
Government, Literature in English, Geography, Agricultural Science,
Commerce, Financial Accounting, Computer Studies, Further Mathematics,
Civic Education

## Courses

Computer Science, Medicine & Surgery, Law, Accounting,
Mechanical Engineering, Electrical Engineering, Mass Communication,
Agriculture, Economics, Nursing
