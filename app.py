"""
Job Skill Analytics — Home: Live Market Pulse.
Run: streamlit run app.py
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from theme import inject_pro_theme, inject_home_bg, live_header, sidebar_live_refresh, CHART_COLORS
from skill_utils import load_jobs, get_all_skills_series, get_top_skills

st.set_page_config(
    page_title="Job Skill Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)
inject_pro_theme()
inject_home_bg()
sidebar_live_refresh(include_title=True)


@st.cache_data
def _get_data():
    df = load_jobs()
    return df, get_all_skills_series(df)


# ---- Home: Live Market Pulse ----
st.title("Live Market Pulse")
live_header("Current job market analysis", "Skills and demand across recent postings")

with st.spinner("Loading live data..."):
    df, skills_series = _get_data()

# Metrics
with_skills = skills_series.apply(len).gt(0).sum()
all_counts = skills_series.explode().value_counts()
cities = df["search_city"].dropna().nunique() if "search_city" in df.columns else 0
top1 = get_top_skills(df, top_n=1, skills_series=skills_series)
top1_name = top1.index[0] if len(top1) else "—"
top1_pct = (top1.iloc[0] / max(with_skills, 1)) * 100 if len(top1) else 0

c1, c2, c3, c4, c5, c6 = st.columns(6)
with c1:
    st.metric("Total jobs", f"{len(df):,}")
with c2:
    st.metric("Jobs with skills", f"{with_skills:,}")
with c3:
    st.metric("Unique skills", f"{len(all_counts):,}")
with c4:
    st.metric("Cities", f"{cities:,}")
with c5:
    st.metric("Top skill", f"{top1_name.title()}", delta=f"{top1_pct:.1f}% of jobs")
with c6:
    ai_ml = df["job_title"].astype(str).str.lower().str.contains(
        r"ai|machine learning|ml engineer|nlp|computer vision|prompt engineer|llm|generative ai|data scientist",
        regex=True, na=False
    ).sum()
    st.metric("AI/ML roles", f"{ai_ml:,}")

with st.expander("🤖 Trending: AI & ML roles — try in Personalized Path", expanded=False):
    st.markdown(
        "Explore top skills for **AI Engineer**, **ML Engineer**, **Prompt Engineer**, **Data Scientist**, "
        "**NLP Engineer**, **Computer Vision Engineer**, **LLM Engineer** and 60+ more in **Personalized Path** → Target role."
    )
    if st.button("Go to Personalized Path", key="ai_trend_btn"):
        st.switch_page("pages/3_Personalized_Path.py")

st.divider()

# Hot skills + Top N chart
top_n = st.slider("Top N skills in chart", 5, 40, 15)
top = get_top_skills(df, top_n=top_n, skills_series=skills_series)
hot = get_top_skills(df, top_n=5, skills_series=skills_series)

st.subheader("🔥 Hot skills right now")
hot_html = '<div class="hot-skills-box">' + " ".join(f'<span class="hot-tag">{s.title()}</span>' for s in hot.index) + "</div>"
st.markdown(hot_html, unsafe_allow_html=True)
st.caption("Most in-demand skills by job count.")

col_chart, col_table = st.columns([3, 2])
with col_chart:
    st.subheader("Live demand: top skills by job count")
    fig = go.Figure(go.Bar(
        x=top.values,
        y=top.index,
        orientation="h",
        marker_color=CHART_COLORS[0],
        text=top.values,
        texttemplate="%{text:,}",
        textposition="outside",
    ))
    fig.update_layout(
        margin=dict(l=20, r=60, t=20, b=20),
        xaxis_title="Number of jobs",
        yaxis=dict(autorange="reversed", tickfont=dict(size=14)),
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(size=14, color="#0f172a"),
        showlegend=False,
        height=400,
    )
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

with col_table:
    st.subheader("Skill counts")
    top_df = top.reset_index()
    top_df.columns = ["Skill", "Jobs"]
    st.dataframe(top_df, hide_index=True, use_container_width=True)

st.divider()

# Demand distribution (donut)
st.subheader("Demand distribution (top 10 skills)")
d = get_top_skills(df, top_n=10, skills_series=skills_series)
teal_seq = (CHART_COLORS * 3)[: max(10, len(d))]
fig2 = go.Figure(go.Pie(
    labels=d.index.str.title(),
    values=d.values,
    hole=0.55,
    marker=dict(colors=teal_seq[: len(d)]),
    textinfo="label+percent",
    textposition="outside",
))
fig2.update_layout(
    margin=dict(t=30, b=30, l=30, r=30),
    showlegend=True,
    legend=dict(orientation="h", yanchor="top", y=-0.05, xanchor="center", x=0.5),
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(size=13, color="#0f172a"),
    height=380,
)
st.plotly_chart(fig2, use_container_width=True, config={"displayModeBar": False})

st.divider()
st.subheader("Sample jobs")
sample = df[["job_title", "company", "job_location", "job_type"]].head(10)
st.dataframe(sample, hide_index=True, use_container_width=True)
