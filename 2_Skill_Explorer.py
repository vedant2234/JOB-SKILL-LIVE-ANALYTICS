"""
Skill Explorer: live co-occurrence and matching jobs by focus skill.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from theme import inject_pro_theme, live_header, sidebar_live_refresh, CHART_COLOR
from skill_utils import (
    load_jobs,
    get_all_skills_series,
    get_top_skills,
    get_skill_cooccurrence,
    get_jobs_for_skill,
    filter_jobs,
)


@st.cache_data
def _get_data():
    df = load_jobs()
    return df, get_all_skills_series(df)


def main():
    inject_pro_theme()
    sidebar_live_refresh(include_title=False)

    st.title("Skill Explorer")
    live_header("Live skill analysis", "Drill into skills, co-occurrence, and matching jobs")

    with st.spinner("Loading..."):
        df, skills_series = _get_data()

    top_skills = get_top_skills(df, top_n=100, skills_series=skills_series)
    skill_list = top_skills.index.tolist()

    focus = st.selectbox(
        "Focus skill",
        options=[""] + skill_list,
        format_func=lambda x: "(select)" if x == "" else x,
    )

    if not focus:
        st.info("Select a **focus skill** above to see live co-occurrence and matching jobs.")
        with st.expander("💡 Try popular skills", expanded=False):
            st.markdown("e.g. **Python**, **SQL**, **Machine Learning**, **Excel**, **Tableau**, **Power BI**, **Data Analysis**")
        st.subheader("All skills (top 100)")
        t = top_skills.head(100).reset_index()
        t.columns = ["Skill", "Jobs"]
        st.dataframe(t, hide_index=True, use_container_width=True)
        return

    filtered = filter_jobs(
        df,
        skills_contains=[focus],
        skills_series=skills_series,
    )

    st.metric("Jobs with this skill (after filters)", f"{len(filtered):,}")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader(f"Often paired with «{focus}»")
        co = get_skill_cooccurrence(df, skills_series, focus, top_n=15)
        if co.size:
            fig = go.Figure(go.Bar(
                x=co.values,
                y=co.index,
                orientation="h",
                marker_color=CHART_COLOR,
                text=co.values,
                texttemplate="%{text:,}",
                textposition="outside",
            ))
            fig.update_layout(
                margin=dict(l=20, r=50, t=10, b=10),
                xaxis_title="Jobs",
                yaxis=dict(autorange="reversed", tickfont=dict(size=13)),
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)",
                font=dict(size=13, color="#0f172a"),
                showlegend=False,
                height=360,
            )
            st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        else:
            st.caption("No co-occurrence data.")

    with col2:
        st.subheader(f"Sample jobs with «{focus}»")
        jobs = get_jobs_for_skill(filtered, focus, skills_series, n=15)
        cfg = {"job_link": st.column_config.LinkColumn("URL")} if "job_link" in jobs.columns else {}
        st.dataframe(jobs, hide_index=True, use_container_width=True, column_config=cfg)


main()
