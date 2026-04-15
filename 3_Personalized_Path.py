"""
Personalized Path: live recommendations from your skills or target role.
Elaborate target-role picker (500+ roles including AI/ML), fuzzy matching, up to 1400 jobs.
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from collections import Counter
from theme import inject_pro_theme, live_header, sidebar_live_refresh, CHART_COLOR
from skill_utils import load_jobs, get_all_skills_series, get_top_skills, get_skill_cooccurrence
from job_roles import TARGET_JOB_ROLES, OPT_CUSTOM

TARGET_ROLE_MAX_JOBS = 1400  # 800 + 600 to reduce "no jobs found" and enrich results


def _match_jobs_by_role(df, key, max_jobs):
    """Match jobs by full phrase first; if none, try any word (reduces 'no jobs found')."""
    if not key or not str(key).strip():
        return pd.DataFrame()
    titles = df["job_title"].astype(str).str.lower()
    key_lower = str(key).strip().lower()
    # 1) Full phrase
    mask = titles.str.contains(key_lower, na=False)
    if mask.sum() > 0:
        return df.loc[mask].head(max_jobs)
    # 2) Any word (skip very short tokens)
    words = [w for w in key_lower.split() if len(w) > 1]
    if not words:
        return pd.DataFrame()
    mask = titles.apply(lambda t: any(w in t for w in words))
    return df.loc[mask].head(max_jobs)


@st.cache_data
def _get_data():
    df = load_jobs()
    return df, get_all_skills_series(df)


def main():
    inject_pro_theme()
    sidebar_live_refresh(include_title=False)

    st.title("Personalized Path")
    live_header("Live recommendations", "Next skills to learn based on your profile or target role")

    with st.spinner("Loading..."):
        df, skills_series = _get_data()

    top_all = get_top_skills(df, top_n=100, skills_series=skills_series)
    skill_options = top_all.index.tolist()

    mode = st.radio("Recommend by", ["Skills you have", "Target role (job title)"], horizontal=True)

    if mode == "Skills you have":
        current = st.multiselect("Select skills you already have", options=skill_options, max_selections=5)
        n = st.slider("Number of recommendations", 5, 25, 10)

        if not current:
            st.info("Select one or more skills above to get live recommendations.")
            return

        rec_counts = Counter()
        for s in current:
            co = get_skill_cooccurrence(df, skills_series, s, top_n=50)
            for skill, cnt in co.items():
                if skill not in [c.lower() for c in current]:
                    rec_counts[skill] += cnt

        recs = pd.Series(rec_counts).sort_values(ascending=False).head(n)
        if recs.size == 0:
            st.warning("No additional skills found that often appear with yours.")
            return

        st.subheader("Recommended next skills")
        st.caption("Skills that frequently co-occur with your current skills in job postings.")

        fig = go.Figure(go.Bar(
            x=recs.values,
            y=recs.index,
            orientation="h",
            marker_color=CHART_COLOR,
            text=recs.values,
            texttemplate="%{text:,}",
            textposition="outside",
        ))
        fig.update_layout(
            margin=dict(l=20, r=50, t=10, b=10),
            xaxis_title="Co-occurrences",
            yaxis=dict(autorange="reversed", tickfont=dict(size=13)),
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(size=13, color="#ffffff"),
            showlegend=False,
            height=380,
        )
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

        r = recs.reset_index()
        r.columns = ["Skill", "Score"]
        st.dataframe(r, hide_index=True, use_container_width=True)

    else:
        st.markdown("#### 🎯 Target role or job title")
        role_choice = st.selectbox(
            "Choose from 500+ roles (incl. AI/ML) or type your own",
            options=[OPT_CUSTOM] + TARGET_JOB_ROLES,
            index=0,
        )
        if role_choice == OPT_CUSTOM:
            target = st.text_input("Type your target role or job title", "", placeholder="e.g. Data Scientist, AI Engineer")
        else:
            target = role_choice
        n = st.slider("Top skills to show", 5, 30, 15)

        if not target or not str(target).strip():
            st.info("Select a role above or type your own to see top skills for that job.")
            return

        subset = _match_jobs_by_role(df, target, TARGET_ROLE_MAX_JOBS)
        if len(subset) == 0:
            st.warning(
                f"No jobs found matching «{target}». Try: a shorter term (e.g. **Analyst**, **Engineer**), "
                "or pick a similar role from the dropdown (e.g. **Data Scientist**, **AI Engineer**)."
            )
            return

        sub_skills = skills_series.reindex(subset.index)
        c = Counter()
        for lst in sub_skills.dropna():
            if isinstance(lst, list):
                c.update(lst)
        role_skills = pd.Series(c).sort_values(ascending=False).head(n)

        st.metric("Jobs matching this role", f"{len(subset):,}")
        st.subheader(f"Top skills for «{target}»")

        fig = go.Figure(go.Bar(
            x=role_skills.values,
            y=role_skills.index,
            orientation="h",
            marker_color=CHART_COLOR,
            text=role_skills.values,
            texttemplate="%{text:,}",
            textposition="outside",
        ))
        fig.update_layout(
            margin=dict(l=20, r=50, t=10, b=10),
            xaxis_title="Jobs",
            yaxis=dict(autorange="reversed", tickfont=dict(size=13)),
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(size=13, color="#ffffff"),
            showlegend=False,
            height=380,
        )
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

        rd = role_skills.reset_index()
        rd.columns = ["Skill", "Jobs"]
        st.dataframe(rd, hide_index=True, use_container_width=True)


main()
