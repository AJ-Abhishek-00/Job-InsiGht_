import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------
# Page config
# ---------------------------
st.set_page_config(
    page_title="Job Market & Salary Insights",
    layout="wide"
)

# ---------------------------
# Load data
# ---------------------------
@st.cache_data
def load_data():
    return pd.read_csv("data/job_postings.csv")

df = load_data()

# ---------------------------
# Title
# ---------------------------
st.title("📊 Job Market & Salary Insights Tool")
st.markdown("**Market intelligence to help freshers decide what skills to learn**")
st.markdown("---")

# ---------------------------
# Sidebar Filters
# ---------------------------
st.sidebar.header("🔍 Filters")

city = st.sidebar.selectbox(
    "City",
    ["All"] + sorted(df["City"].unique())
)

role = st.sidebar.selectbox(
    "Job Role",
    ["All"] + sorted(df["Job_Role"].unique())
)

# ---------------------------
# Apply filters
# ---------------------------
filtered = df.copy()

if city != "All":
    filtered = filtered[filtered["City"] == city]

if role != "All":
    filtered = filtered[filtered["Job_Role"] == role]

# ---------------------------
# KPIs
# ---------------------------
col1, col2, col3 = st.columns(3)

col1.metric("Total Job Postings", len(filtered))
col2.metric("Average Salary (₹)", f"{filtered['Salary'].mean():,.0f}")
col3.metric("Companies Hiring", filtered["Company"].nunique())

st.markdown("---")

# ==================================================
# 🔥 Job Demand by Role (FIXED)
# ==================================================
st.subheader("🔥 Job Demand by Role")

role_counts_df = pd.DataFrame({
    "Job_Role": filtered["Job_Role"].value_counts().index,
    "Count": filtered["Job_Role"].value_counts().values
})

fig1 = px.bar(
    role_counts_df,
    x="Job_Role",
    y="Count",
    title="Job Demand by Role",
    labels={"Job_Role": "Job Role", "Count": "Number of Jobs"}
)

st.plotly_chart(fig1, use_container_width=True)

# ==================================================
# 💰 Salary by Experience Level
# ==================================================
st.subheader("💰 Average Salary by Experience Level")

salary_exp_df = (
    filtered
    .groupby("Experience_Level", as_index=False)["Salary"]
    .mean()
)

fig2 = px.bar(
    salary_exp_df,
    x="Experience_Level",
    y="Salary",
    title="Salary vs Experience Level",
    labels={
        "Experience_Level": "Experience Level",
        "Salary": "Average Salary (₹)"
    }
)

st.plotly_chart(fig2, use_container_width=True)

# ==================================================
# 🛠 Top 10 In-Demand Skills (FIXED)
# ==================================================
st.subheader("🛠 Top 10 In-Demand Skills")

skill_series = (
    filtered["Skills"]
    .str.split(", ")
    .explode()
    .value_counts()
    .head(10)
)

skill_df = pd.DataFrame({
    "Skill": skill_series.index,
    "Demand": skill_series.values
})

fig3 = px.bar(
    skill_df,
    x="Skill",
    y="Demand",
    title="Top 10 In-Demand Skills",
    labels={"Skill": "Skill", "Demand": "Demand"}
)

st.plotly_chart(fig3, use_container_width=True)

# ---------------------------
# Footer
# ---------------------------
st.markdown("---")
st.success("✅ Dashboard running successfully")
