PROJECT TOPIC: DESIGN AND IMPLEMENTATION OF A RECOMMENDER MODEL FOR COURSE SELECTION FOR SECONDARY SCHOOL STUDENTS.


System modules

Five pieces, each independently buildable and testable:

Data layer — the subject-scores-to-course dataset (coming later), plus a small config defining your subject list and your course/programme list (keep this to 8–12 courses for a tractable multi-class problem).
Rule engine — an eligibility filter. For each course, a set of required subjects and minimum pass thresholds (e.g., "Computer Science requires Mathematics ≥ 50, Physics ≥ 45, English ≥ 40"). Written as a simple Python dict or a small JSON/DB table, not hardcoded logic scattered through your code — this makes it easy to justify and defend as a design choice.
ML engine — Random Forest classifier trained on subject scores → course label, producing class probabilities (not just a single label) so you can rank courses by fit.
Recommendation module — combines the two: run the rule engine first to get the eligible course set, run the Random Forest to get probability scores across all courses, then re-rank by restricting to eligible courses and sorting by probability. Output: top 3 recommended courses with their probability/confidence.
Interface + storage — where a student enters/uploads grades and sees results, and a database that logs each submission (useful for your "system testing" and possibly for later retraining).
Suggested build order

Build and test each piece in isolation before wiring them together — this also maps cleanly onto Agile sprints for your methodology chapter.

Finalize subject list and course list.System modules

Five pieces, each independently buildable and testable:

Data layer — the subject-scores-to-course dataset (coming later), plus a small config defining your subject list and your course/programme list (keep this to 8–12 courses for a tractable multi-class problem).
Rule engine — an eligibility filter. For each course, a set of required subjects and minimum pass thresholds (e.g., "Computer Science requires Mathematics ≥ 50, Physics ≥ 45, English ≥ 40"). Written as a simple Python dict or a small JSON/DB table, not hardcoded logic scattered through your code — this makes it easy to justify and defend as a design choice.
ML engine — Random Forest classifier trained on subject scores → course label, producing class probabilities (not just a single label) so you can rank courses by fit.
Recommendation module — combines the two: run the rule engine first to get the eligible course set, run the Random Forest to get probability scores across all courses, then re-rank by restricting to eligible courses and sorting by probability. Output: top 3 recommended courses with their probability/confidence.
Interface + storage — where a student enters/uploads grades and sees results, and a database that logs each submission (useful for your "system testing" and possibly for later retraining).
Suggested build order

Build and test each piece in isolation before wiring them together — this also maps cleanly onto Agile sprints for your methodology chapter.

Finalize subject list and course list.
Write the eligibility rule dictionary and unit-test it against a few hand-crafted student examples.
Once you have data: preprocessing (handle missing subjects, encode course labels, scale scores).
Train/test split (80/20, matching your proposal), train Random Forest, tune with GridSearchCV, evaluate with confusion matrix, accuracy, precision, recall, F1, and feature importance (this last one is a nice RF-specific result the reference project's SVM couldn't easily give you).
Wire rule engine + RF together into one recommend(student_scores) function.
Build the interface around that function.
Add the database to persist submissions.
System/user testing.
Libraries

Core / data

pandas, numpy — data handling
scikit-learn — RandomForestClassifier, train_test_split, GridSearchCV, LabelEncoder, StandardScaler, metrics (accuracy_score, classification_report, confusion_matrix)
joblib — save/load the trained model so the app doesn't retrain on every request
matplotlib, seaborn — confusion matrix plots, feature importance charts for Chapter 4 results (mirrors the reference project's confusion matrix/ROC figures)

Backend / interface — pick one path:

Fast prototype path: streamlit — builds a working web UI (form inputs + results) in very little code, good if your priority is a working demo over a "real" multi-tier web app.
Closer-to-proposal path (matches your three-layer architecture description): Flask or FastAPI for the application layer, plain HTML/CSS/JS (or Bootstrap) for the presentation layer.

Data layer

sqlite3 (via Python's built-in sqlite3 module, or SQLAlchemy as an ORM) — simplest relational DB for a project this size; no separate server needed. Use MySQL/PostgreSQL only if you specifically want to demonstrate a client-server DB setup.

Environment

A virtual environment (venv or conda) and a requirements.txt pinning versions — you'll want this reproducible for your appendix source code.
Jupyter/Colab notebook for the experimentation and model-tuning phase, separate from your final app code.
Suggested folder structure
course-recommender/
├── data/
│   └── students.csv
├── src/
│   ├── rules.py          # eligibility rule engine
│   ├── preprocess.py     # cleaning, encoding, scaling
│   ├── train_model.py    # RF training + evaluation
│   ├── recommend.py      # combines rules + model → ranked output
│   └── model.pkl         # saved trained model
├── app/
│   ├── app.py             # Flask/Streamlit entrypoint
│   └── templates/         # if Flask
├── notebooks/
│   └── exploration.ipynb
├── requirements.txt
└── README.md
Write the eligibility rule dictionary and unit-test it against a few hand-crafted student examples.
Once you have data: preprocessing (handle missing subjects, encode course labels, scale scores).
Train/test split (80/20, matching your proposal), train Random Forest, tune with GridSearchCV, evaluate with confusion matrix, accuracy, precision, recall, F1, and feature importance (this last one is a nice RF-specific result the reference project's SVM couldn't easily give you).
Wire rule engine + RF together into one recommend(student_scores) function.
Build the interface around that function.
Add the database to persist submissions.
System/user testing.
Libraries

Core / data

pandas, numpy — data handling
scikit-learn — RandomForestClassifier, train_test_split, GridSearchCV, LabelEncoder, StandardScaler, metrics (accuracy_score, classification_report, confusion_matrix)
joblib — save/load the trained model so the app doesn't retrain on every request
matplotlib, seaborn — confusion matrix plots, feature importance charts for Chapter 4 results (mirrors the reference project's confusion matrix/ROC figures)

Backend / interface — pick one path:

Fast prototype path: streamlit — builds a working web UI (form inputs + results) in very little code, good if your priority is a working demo over a "real" multi-tier web app.
Closer-to-proposal path (matches your three-layer architecture description): Flask or FastAPI for the application layer, plain HTML/CSS/JS (or Bootstrap) for the presentation layer.

Data layer

sqlite3 (via Python's built-in sqlite3 module, or SQLAlchemy as an ORM) — simplest relational DB for a project this size; no separate server needed. Use MySQL/PostgreSQL only if you specifically want to demonstrate a client-server DB setup.

Environment

A virtual environment (venv or conda) and a requirements.txt pinning versions — you'll want this reproducible for your appendix source code.
Jupyter/Colab notebook for the experimentation and model-tuning phase, separate from your final app code.
Suggested folder structure
course-recommender/
├── data/
│   └── students.csv
├── src/
│   ├── rules.py          # eligibility rule engine
│   ├── preprocess.py     # cleaning, encoding, scaling
│   ├── train_model.py    # RF training + evaluation
│   ├── recommend.py      # combines rules + model → ranked output
│   └── model.pkl         # saved trained model
├── app/
│   ├── app.py             # Flask/Streamlit entrypoint
│   └── templates/         # if Flask
├── notebooks/
│   └── exploration.ipynb
├── requirements.txt
└── README.md