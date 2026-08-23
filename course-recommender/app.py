"""
Course Recommender — Streamlit Application
Recommender system for course selection for Nigerian secondary school students.
"""
import streamlit as st
import os, sys, json
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px

# Ensure src is importable
sys.path.insert(0, os.path.dirname(__file__))

from src.config import SUBJECTS, COURSES, score_to_grade, grade_to_description
from src.rules import check_eligibility, ELIGIBILITY_RULES
from src.database import save_submission, get_submission_count

# ── Page Config ─────────────────────────────────────────────────────
st.set_page_config(
    page_title="Course Recommender — WAEC/NECO",
    page_icon=":material/school:",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ──────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
* { font-family: 'Inter', sans-serif; }

.main-header {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    padding: 2.5rem 2rem;
    border-radius: 1.2rem;
    color: white;
    text-align: center;
    margin-bottom: 2rem;
    box-shadow: 0 8px 32px rgba(48,43,99,0.3);
}
.main-header h1 { font-size: 2.4rem; font-weight: 800; margin-bottom: 0.3rem; }
.main-header p  { font-size: 1.05rem; opacity: 0.85; }

.rec-card {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border-radius: 1rem; padding: 1.4rem 1.6rem;
    color: white; margin-bottom: 1rem;
    box-shadow: 0 4px 20px rgba(102,126,234,0.35);
    transition: transform 0.2s;
}
.rec-card:hover { transform: translateY(-3px); }
.rec-card h3 { margin: 0 0 0.3rem; font-size: 1.3rem; }
.rec-card .prob { font-size: 2rem; font-weight: 800; }

.rec-card-secondary {
    background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    border-radius: 1rem; padding: 1.2rem 1.4rem;
    color: #333; margin-bottom: 0.8rem;
    border-left: 5px solid #667eea;
}

.badge-eligible {
    background: #4CAF50; color: white;
    padding: 0.2rem 0.7rem; border-radius: 1rem;
    font-size: 0.8rem; font-weight: 600;
}
.badge-ineligible {
    background: #f44336; color: white;
    padding: 0.2rem 0.7rem; border-radius: 1rem;
    font-size: 0.8rem; font-weight: 600;
}

.stat-box {
    background: linear-gradient(135deg, #667eea20, #764ba220);
    border: 1px solid #667eea40;
    border-radius: 0.8rem; padding: 1.2rem;
    text-align: center;
}
.stat-box h2 { color: #667eea; margin: 0; font-size: 2rem; }
.stat-box p  { margin: 0.3rem 0 0; color: #666; font-size: 0.9rem; }

.feature-item {
    background: white; border-radius: 0.8rem;
    padding: 1.5rem; text-align: center;
    box-shadow: 0 2px 12px rgba(0,0,0,0.06);
    border: 1px solid #eee;
}
.feature-item h3 { font-size: 1rem; color: #333; margin: 0.5rem 0 0.3rem; }
.feature-item p  { font-size: 0.85rem; color: #888; margin: 0; }
</style>
""", unsafe_allow_html=True)

# ── Helpers ─────────────────────────────────────────────────────────
BASE = os.path.dirname(__file__)
MODEL_EXISTS = os.path.exists(os.path.join(BASE, "models", "model.pkl"))
RESULTS_DIR  = os.path.join(BASE, "results")


def load_metrics():
    path = os.path.join(RESULTS_DIR, "metrics.json")
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return None


# ── Sidebar ─────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## Course Recommender")
    st.markdown("---")
    page = st.radio(
        "Navigation",
        [
            ":material/home: Home",
            ":material/edit_note: Get Recommendation",
            ":material/analytics: Model Performance",
            ":material/rule: Eligibility Rules",
        ],
        label_visibility="collapsed",
    )
    st.markdown("---")
    st.caption(
        f"Model loaded: :material/check_circle:" if MODEL_EXISTS else "Model loaded: :material/cancel:"
    )
    try:
        st.caption(f":material/description: Submissions: {get_submission_count()}")
    except Exception:
        st.caption(":material/description: Submissions: 0")


# ═════════════════════════════════════════════════════════════════════
# PAGE: HOME
# ═════════════════════════════════════════════════════════════════════
if "Home" in page:
    st.markdown("""
    <div class="main-header">
        <h1>Course Recommender System</h1>
        <p>AI-powered course selection guidance for Nigerian secondary school students</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### How It Works")
    cols = st.columns(3)
    features = [
        (
            '<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="#667eea" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"></path><path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"></path></svg>',
            "Enter Your Scores",
            "Input your WAEC/NECO subject scores across 15 subjects",
        ),
        (
            '<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="#667eea" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="4" width="16" height="16" rx="2" ry="2"></rect><rect x="9" y="9" width="6" height="6"></rect><line x1="9" y1="1" x2="9" y2="4"></line><line x1="15" y1="1" x2="15" y2="4"></line><line x1="9" y1="20" x2="9" y2="23"></line><line x1="15" y1="20" x2="15" y2="23"></line><line x1="20" y1="9" x2="23" y2="9"></line><line x1="20" y1="15" x2="23" y2="15"></line><line x1="1" y1="9" x2="4" y2="9"></line><line x1="1" y1="15" x2="4" y2="15"></line></svg>',
            "AI Analysis",
            "Random Forest ML model analyses your score profile against trained patterns",
        ),
        (
            '<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="#667eea" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><circle cx="12" cy="12" r="6"></circle><circle cx="12" cy="12" r="2"></circle></svg>',
            "Get Recommendations",
            "Receive top 3 course recommendations ranked by fit and eligibility",
        ),
    ]
    for col, (icon_html, title, desc) in zip(cols, features):
        with col:
            st.markdown(f"""
            <div class="feature-item">
                <div style="margin-bottom:0.5rem">{icon_html}</div>
                <h3>{title}</h3>
                <p>{desc}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("")
    cols2 = st.columns(4)
    stats = [
        ("15", "WAEC Subjects"),
        ("10", "University Courses"),
        ("2,000", "Training Samples"),
        ("80/20", "Train / Test Split"),
    ]
    for col, (val, label) in zip(cols2, stats):
        with col:
            st.markdown(f"""
            <div class="stat-box"><h2>{val}</h2><p>{label}</p></div>
            """, unsafe_allow_html=True)

    if not MODEL_EXISTS:
        st.markdown("---")
        st.warning("The ML model has not been trained yet. Please run the training script first:", icon=":material/warning:")
        st.code("cd course-recommender\npip install -r requirements.txt\npython -m src.train_model", language="bash")


# ═════════════════════════════════════════════════════════════════════
# PAGE: GET RECOMMENDATION
# ═════════════════════════════════════════════════════════════════════
elif "Get Recommendation" in page:
    st.markdown("""
    <div class="main-header">
        <h1>Enter Your Scores</h1>
        <p>Input your WAEC/NECO subject scores (0 – 100) to get personalised course recommendations</p>
    </div>
    """, unsafe_allow_html=True)

    if not MODEL_EXISTS:
        st.error("Model not trained yet. Run `python -m src.train_model` first.", icon=":material/error:")
        st.stop()

    # Student name
    student_name = st.text_input("Your Name (optional)", placeholder="e.g. Gideon Adeyemi")

    st.markdown("#### Subject Scores")
    st.caption("Enter scores from 0 to 100. Leave at 0 for subjects you didn't take.")

    # Score inputs in 3 columns
    scores = {}
    cols_per_row = 3
    for i in range(0, len(SUBJECTS), cols_per_row):
        cols = st.columns(cols_per_row)
        for j, col in enumerate(cols):
            idx = i + j
            if idx < len(SUBJECTS):
                subject = SUBJECTS[idx]
                with col:
                    val = st.number_input(
                        subject, min_value=0, max_value=100, value=0,
                        step=1, key=f"score_{idx}",
                    )
                    scores[subject] = val

    st.markdown("---")

    if st.button("Get My Recommendations", type="primary", use_container_width=True, icon=":material/auto_awesome:"):
        # Check at least some scores are entered
        if sum(scores.values()) == 0:
            st.warning("Please enter at least some subject scores.", icon=":material/warning:")
            st.stop()

        with st.spinner("Analysing your scores …"):
            from src.recommend import recommend
            result = recommend(scores, top_n=3)

        # ── Grade Summary ───────────────────────────────────────────
        st.markdown("### Your Score Summary")
        grade_data = []
        for s in SUBJECTS:
            sc = scores[s]
            g = score_to_grade(sc)
            grade_data.append({"Subject": s, "Score": sc, "Grade": g,
                               "Remark": grade_to_description(g)})
        df_grades = pd.DataFrame(grade_data)
        st.dataframe(df_grades, use_container_width=True, hide_index=True)

        # ── Top Recommendations ─────────────────────────────────────
        st.markdown("---")
        st.markdown("### Your Top Recommendations")

        if len(result["recommendations"]) == 0:
            st.error("You are not eligible for any of the tracked courses based on your scores. "
                     "Consider improving scores in key subjects.", icon=":material/info:")
        else:
            for i, rec in enumerate(result["recommendations"]):
                prob_pct = rec["probability"] * 100
                if i == 0:
                    st.markdown(f"""
                    <div class="rec-card">
                        <div style="display:flex;justify-content:space-between;align-items:center">
                            <div>
                                <span style="font-size:0.75rem;opacity:0.9;letter-spacing:1px;font-weight:700;text-transform:uppercase;background:rgba(255,255,255,0.2);padding:2px 8px;border-radius:4px">Top Fit</span>
                                <h3 style="margin-top:0.4rem">{rec['course']}</h3>
                            </div>
                            <div class="prob">{prob_pct:.1f}%</div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div class="rec-card-secondary">
                        <div style="display:flex;justify-content:space-between;align-items:center">
                            <div>
                                <span style="font-size:0.75rem;color:#667eea;font-weight:700;letter-spacing:0.5px;text-transform:uppercase;background:#eef2ff;padding:2px 8px;border-radius:4px">Rank #{i+1}</span>
                                <h3 style="margin:0.4rem 0 0">{rec['course']}</h3>
                            </div>
                            <div style="font-size:1.5rem;font-weight:700;color:#667eea">{prob_pct:.1f}%</div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

        # ── Probability Bar Chart ───────────────────────────────────
        st.markdown("### Course Probability Scores")
        all_probs = result["all_probabilities"]
        prob_df = pd.DataFrame([
            {"Course": c, "Probability": p * 100,
             "Status": "Eligible" if c in result["eligible_courses"] else "Ineligible"}
            for c, p in sorted(all_probs.items(), key=lambda x: x[1], reverse=True)
        ])
        fig = px.bar(
            prob_df, x="Probability", y="Course", color="Status",
            orientation="h",
            color_discrete_map={"Eligible": "#667eea", "Ineligible": "#ccc"},
            labels={"Probability": "Confidence (%)"},
        )
        fig.update_layout(
            height=420, yaxis=dict(autorange="reversed"),
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(family="Inter"),
        )
        st.plotly_chart(fig, use_container_width=True)

        # ── Radar Chart ─────────────────────────────────────────────
        st.markdown("### Score Profile")
        active_subjects = [s for s in SUBJECTS if scores[s] > 0]
        if active_subjects:
            radar_vals = [scores[s] for s in active_subjects] + [scores[active_subjects[0]]]
            radar_labels = active_subjects + [active_subjects[0]]
            fig_radar = go.Figure(go.Scatterpolar(
                r=radar_vals, theta=radar_labels,
                fill="toself", fillcolor="rgba(102,126,234,0.2)",
                line=dict(color="#667eea", width=2),
            ))
            fig_radar.update_layout(
                polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
                height=450, font=dict(family="Inter"),
            )
            st.plotly_chart(fig_radar, use_container_width=True)

        # ── Eligibility Details ─────────────────────────────────────
        with st.expander("Detailed Eligibility Breakdown", icon=":material/fact_check:"):
            for course, info in result["eligibility"].items():
                badge = "eligible" if info["eligible"] else "ineligible"
                st.markdown(
                    f'**{course}** <span class="badge-{badge}">'
                    f'{"Eligible" if info["eligible"] else "Ineligible"}</span>',
                    unsafe_allow_html=True,
                )
                if info["unmet"]:
                    for u in info["unmet"]:
                        st.caption(f"  ↳ {u['subject']}: need {u['required']}, got {u['actual']}")
                st.markdown("")

        # ── Save to DB ──────────────────────────────────────────────
        recs_for_db = [{"course": r["course"], "probability": round(r["probability"], 4)}
                       for r in result["recommendations"]]
        save_submission(student_name, scores, recs_for_db, result["eligible_courses"])
        st.success("Your results have been saved.", icon=":material/check_circle:")


# ═════════════════════════════════════════════════════════════════════
# PAGE: MODEL PERFORMANCE
# ═════════════════════════════════════════════════════════════════════
elif "Model Performance" in page:
    st.markdown("""
    <div class="main-header">
        <h1>Model Performance</h1>
        <p>Evaluation metrics from the trained Random Forest classifier</p>
    </div>
    """, unsafe_allow_html=True)

    metrics = load_metrics()
    if metrics is None:
        st.warning("No metrics found. Train the model first.", icon=":material/warning:")
        st.stop()

    # Headline metrics
    acc = metrics["accuracy"]
    report = metrics["classification_report"]
    c1, c2, c3 = st.columns(3)
    c1.metric("Accuracy", f"{acc*100:.1f}%")
    c2.metric("Macro F1", f"{report['macro avg']['f1-score']*100:.1f}%")
    c3.metric("Weighted F1", f"{report['weighted avg']['f1-score']*100:.1f}%")

    st.markdown("---")

    # Per-class metrics table
    st.markdown("### Per-Course Classification Report")
    rows = []
    for course in COURSES:
        if course in report:
            r = report[course]
            rows.append({
                "Course": course,
                "Precision": f"{r['precision']*100:.1f}%",
                "Recall": f"{r['recall']*100:.1f}%",
                "F1-Score": f"{r['f1-score']*100:.1f}%",
                "Support": int(r["support"]),
            })
    st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

    # Confusion Matrix image
    cm_path = os.path.join(RESULTS_DIR, "confusion_matrix.png")
    fi_path = os.path.join(RESULTS_DIR, "feature_importance.png")

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("### Confusion Matrix")
        if os.path.exists(cm_path):
            st.image(cm_path, use_container_width=True)
        else:
            st.info("Image not found.")
    with col_b:
        st.markdown("### Feature Importance")
        if os.path.exists(fi_path):
            st.image(fi_path, use_container_width=True)
        else:
            st.info("Image not found.")

    # Interactive feature importance
    st.markdown("### Interactive Feature Importance")
    feat_imp = metrics.get("feature_importance", {})
    if feat_imp:
        fi_df = pd.DataFrame([
            {"Subject": k, "Importance": v} for k, v in feat_imp.items()
        ])
        fig = px.bar(fi_df, x="Importance", y="Subject", orientation="h",
                     color="Importance", color_continuous_scale="Viridis")
        fig.update_layout(
            height=500, yaxis=dict(autorange="reversed"),
            plot_bgcolor="rgba(0,0,0,0)", font=dict(family="Inter"),
        )
        st.plotly_chart(fig, use_container_width=True)


# ═════════════════════════════════════════════════════════════════════
# PAGE: ELIGIBILITY RULES
# ═════════════════════════════════════════════════════════════════════
elif "Eligibility Rules" in page:
    st.markdown("""
    <div class="main-header">
        <h1>Eligibility Rules</h1>
        <p>Minimum WAEC/NECO subject score requirements for each course</p>
    </div>
    """, unsafe_allow_html=True)

    st.caption(
        "Each course requires minimum scores in specific subjects. "
        "A score of 50 corresponds to a Credit (C6) grade."
    )

    for course, reqs in ELIGIBILITY_RULES.items():
        with st.expander(course, icon=":material/school:"):
            req_df = pd.DataFrame([
                {"Subject": s, "Minimum Score": m, "Minimum Grade": score_to_grade(m)}
                for s, m in reqs.items()
            ])
            st.dataframe(req_df, use_container_width=True, hide_index=True)

    # Summary table
    st.markdown("### Summary Table")
    rows = []
    for course, reqs in ELIGIBILITY_RULES.items():
        row = {"Course": course}
        for s in SUBJECTS:
            row[s] = reqs.get(s, "—")
        rows.append(row)
    summary_df = pd.DataFrame(rows).set_index("Course")
    st.dataframe(summary_df, use_container_width=True)

