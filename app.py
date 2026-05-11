# ============================================================
#  Student Performance Analysis System
#  Libraries: streamlit, pandas, matplotlib
# ============================================================

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# ── Page configuration ───────────────────────────────────────
st.set_page_config(
    page_title="Student Performance Analysis",
    page_icon="🎓",
    layout="centered",
)

# ── Custom CSS for a clean look ──────────────────────────────
st.markdown("""
    <style>
        .main { background-color: #f8f9fa; }
        .stat-box {
            background: white;
            border-radius: 12px;
            padding: 16px 20px;
            text-align: center;
            box-shadow: 0 2px 8px rgba(0,0,0,0.07);
            margin-bottom: 8px;
        }
        .stat-label { font-size: 13px; color: #6c757d; margin-bottom: 4px; }
        .stat-value { font-size: 28px; font-weight: 700; color: #212529; }
        .pass-badge {
            background: #d4edda; color: #155724;
            border-radius: 20px; padding: 6px 20px;
            font-size: 18px; font-weight: 700;
            display: inline-block;
        }
        .fail-badge {
            background: #f8d7da; color: #721c24;
            border-radius: 20px; padding: 6px 20px;
            font-size: 18px; font-weight: 700;
            display: inline-block;
        }
        .section-title {
            font-size: 20px; font-weight: 700;
            color: #343a40; margin-bottom: 12px;
        }
    </style>
""", unsafe_allow_html=True)

# ── App title ────────────────────────────────────────────────
st.title("🎓 Student Performance Analysis System")
st.markdown("Enter student details below to analyze academic performance.")
st.divider()

# ── Helper: letter grade ─────────────────────────────────────
def get_letter_grade(score):
    """Return letter grade and colour for a numeric score."""
    if score >= 90:
        return "A", "#28a745"
    elif score >= 80:
        return "B", "#17a2b8"
    elif score >= 70:
        return "C", "#ffc107"
    elif score >= 60:
        return "D", "#fd7e14"
    else:
        return "F", "#dc3545"

# ════════════════════════════════════════════════════════════
#  SECTION 1 – Student Input
# ════════════════════════════════════════════════════════════
st.markdown('<div class="section-title">📋 Student Information</div>',
            unsafe_allow_html=True)

# Student name input
student_name = st.text_input(
    "Student Name",
    placeholder="e.g. Ahmed Hassan",
    help="Enter the full name of the student",
)

# Grade inputs side-by-side
col1, col2, col3 = st.columns(3)

with col1:
    math_grade = st.number_input(
        "Math Grade",
        min_value=0,
        max_value=100,
        value=0,
        step=1,
        help="Enter a score between 0 and 100",
    )

with col2:
    science_grade = st.number_input(
        "Science Grade",
        min_value=0,
        max_value=100,
        value=0,
        step=1,
        help="Enter a score between 0 and 100",
    )

with col3:
    english_grade = st.number_input(
        "English Grade",
        min_value=0,
        max_value=100,
        value=0,
        step=1,
        help="Enter a score between 0 and 100",
    )

st.divider()

# ── Analyse button ───────────────────────────────────────────
analyse_clicked = st.button("🔍 Analyse Performance", use_container_width=True,
                            type="primary")

# ════════════════════════════════════════════════════════════
#  SECTION 2 – Validation & Calculations
# ════════════════════════════════════════════════════════════
if analyse_clicked:

    # ── Input validation ─────────────────────────────────────
    errors = []

    if not student_name.strip():
        errors.append("⚠️ Please enter the student's name.")

    if errors:
        for err in errors:
            st.error(err)
        st.stop()

    # ── Core calculations ────────────────────────────────────
    grades      = [math_grade, science_grade, english_grade]
    subjects    = ["Math", "Science", "English"]
    average     = sum(grades) / len(grades)
    highest     = max(grades)
    lowest      = min(grades)
    pass_status = average >= 60          # 60 is the passing threshold

    # ════════════════════════════════════════════════════════
    #  SECTION 3 – Student Info Header
    # ════════════════════════════════════════════════════════
    st.markdown(f"### Results for **{student_name.strip()}**")

    # Pass / Fail badge
    if pass_status:
        st.markdown('<span class="pass-badge">✅ PASS</span>',
                    unsafe_allow_html=True)
    else:
        st.markdown('<span class="fail-badge">❌ FAIL</span>',
                    unsafe_allow_html=True)

    st.markdown("")   # spacing

    # ════════════════════════════════════════════════════════
    #  SECTION 4 – Statistics Cards
    # ════════════════════════════════════════════════════════
    st.markdown('<div class="section-title">📊 Performance Statistics</div>',
                unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(f"""
            <div class="stat-box">
                <div class="stat-label">📈 Average Grade</div>
                <div class="stat-value">{average:.1f}</div>
            </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
            <div class="stat-box">
                <div class="stat-label">🏆 Highest Grade</div>
                <div class="stat-value">{highest}</div>
            </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown(f"""
            <div class="stat-box">
                <div class="stat-label">📉 Lowest Grade</div>
                <div class="stat-value">{lowest}</div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("")

    # ════════════════════════════════════════════════════════
    #  SECTION 5 – Grades Table
    # ════════════════════════════════════════════════════════
    st.markdown('<div class="section-title">📋 Grade Breakdown</div>',
                unsafe_allow_html=True)

    # Build a styled DataFrame
    table_data = []
    for subject, score in zip(subjects, grades):
        letter, _ = get_letter_grade(score)
        status     = "✅ Pass" if score >= 60 else "❌ Fail"
        table_data.append({
            "Subject":      subject,
            "Score":        score,
            "Letter Grade": letter,
            "Status":       status,
        })

    df = pd.DataFrame(table_data)

    # Append an average row
    avg_letter, _ = get_letter_grade(average)
    avg_row = pd.DataFrame([{
        "Subject":      "**Average**",
        "Score":        round(average, 1),
        "Letter Grade": avg_letter,
        "Status":       "✅ Pass" if pass_status else "❌ Fail",
    }])
    df_display = pd.concat([df, avg_row], ignore_index=True)

    st.dataframe(df_display, use_container_width=True, hide_index=True)

    # ════════════════════════════════════════════════════════
    #  SECTION 6 – Bar Chart
    # ════════════════════════════════════════════════════════
    st.markdown('<div class="section-title">📉 Performance Chart</div>',
                unsafe_allow_html=True)

    # Build bar colours based on grade
    bar_colors = [get_letter_grade(g)[1] for g in grades]

    fig, ax = plt.subplots(figsize=(7, 4))
    fig.patch.set_facecolor("#f8f9fa")
    ax.set_facecolor("#f8f9fa")

    bars = ax.bar(subjects, grades, color=bar_colors,
                  width=0.5, zorder=3, edgecolor="white", linewidth=1.5)

    # Draw passing-threshold line
    ax.axhline(y=60, color="#dc3545", linestyle="--",
               linewidth=1.5, label="Pass threshold (60)", zorder=4)

    # Draw average line
    ax.axhline(y=average, color="#6f42c1", linestyle="-.",
               linewidth=1.5, label=f"Average ({average:.1f})", zorder=4)

    # Annotate bars with score + letter grade
    for bar, score in zip(bars, grades):
        letter, _ = get_letter_grade(score)
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 1.5,
            f"{score} ({letter})",
            ha="center", va="bottom",
            fontsize=11, fontweight="bold", color="#343a40",
        )

    # Styling
    ax.set_ylim(0, 115)
    ax.set_ylabel("Score", fontsize=12, color="#495057")
    ax.set_title(f"Performance Overview — {student_name.strip()}",
                 fontsize=14, fontweight="bold", color="#212529", pad=14)
    ax.tick_params(colors="#495057")
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#dee2e6")
    ax.yaxis.set_tick_params(labelsize=10)
    ax.xaxis.set_tick_params(labelsize=12)
    ax.grid(axis="y", linestyle="--", alpha=0.5, zorder=0)

    # Legend
    legend_patches = [
        mpatches.Patch(color="#28a745", label="A  (90–100)"),
        mpatches.Patch(color="#17a2b8", label="B  (80–89)"),
        mpatches.Patch(color="#ffc107", label="C  (70–79)"),
        mpatches.Patch(color="#fd7e14", label="D  (60–69)"),
        mpatches.Patch(color="#dc3545", label="F  (0–59)"),
    ]
    ax.legend(
        handles=legend_patches,
        loc="upper right",
        fontsize=9,
        framealpha=0.7,
        facecolor="white",
        edgecolor="#dee2e6",
    )

    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

    # ════════════════════════════════════════════════════════
    #  SECTION 7 – Summary Note
    # ════════════════════════════════════════════════════════
    st.divider()
    if pass_status:
        if average >= 90:
            msg = f"🌟 Outstanding! **{student_name.strip()}** achieved an excellent average of **{average:.1f}**. Keep it up!"
        elif average >= 80:
            msg = f"👍 Great work! **{student_name.strip()}** has a strong average of **{average:.1f}**."
        else:
            msg = f"✅ **{student_name.strip()}** passed with an average of **{average:.1f}**. There is room to improve!"
        st.success(msg)
    else:
        weakest = subjects[grades.index(lowest)]
        msg = (
            f"❌ **{student_name.strip()}** did not pass (average: **{average:.1f}**)."
            f" Focus on **{weakest}** which had the lowest score of **{lowest}**."
        )
        st.error(msg)

# ── Placeholder when nothing is submitted yet ────────────────
else:
    st.info("👆 Fill in the student details above and click **Analyse Performance** to see results.")
