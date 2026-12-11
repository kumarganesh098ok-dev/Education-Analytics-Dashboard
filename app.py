import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Education Analytics Dashboard",
    page_icon="🎓",
    layout="wide"
)

@st.cache_data
def load_data():
    df = pd.read_csv("CUsersBITTUDownloadsEducationDataset_2023-24.csv.csv")
    df.columns = df.columns.str.replace("\n", " ", regex=False).str.strip()
    return df

df = load_data()

st.title("🎓 Education Analytics Dashboard")
st.markdown("**Academic Year 2023–24 | District-wise Education Analysis**")
st.markdown("---")

# Sidebar Filter
st.sidebar.title("Dashboard Filters")

districts = ["All Districts"] + sorted(df["District"].dropna().unique().tolist())

selected_district = st.sidebar.selectbox("Select District", districts)

if selected_district == "All Districts":
    data = df.copy()
else:
    data = df[df["District"] == selected_district]

# KPI Cards
total_schools = data["No of Schools - Total"].sum()
total_students = data["No of Students - Total"].sum()
total_boys = data["No of Students - Boys"].sum()
total_girls = data["No of Students - Girls"].sum()

c1, c2, c3, c4 = st.columns(4)

c1.metric("🏫 Total Schools", f"{total_schools:,.0f}")
c2.metric("🎓 Total Students", f"{total_students:,.0f}")
c3.metric("👦 Total Boys", f"{total_boys:,.0f}")
c4.metric("👧 Total Girls", f"{total_girls:,.0f}")

st.markdown("---")

# School Analysis
st.subheader("🏫 School Distribution")

school_cols = [
    "No of Schools - Primary",
    "No of Schools - Middle",
    "No of Schools - Sec",
    "No of Schools - Sr. Sec"
]

school_data = data[["District"] + school_cols].melt(
    id_vars="District",
    var_name="School Category",
    value_name="Number of Schools"
)

fig1 = px.bar(
    school_data,
    x="District",
    y="Number of Schools",
    color="School Category",
    barmode="group",
    title="District-wise School Distribution"
)

st.plotly_chart(fig1, use_container_width=True)

# Gender Analysis
st.subheader("👨‍🎓 Gender Distribution")

gender_data = pd.DataFrame({
    "Gender": ["Boys", "Girls"],
    "Students": [total_boys, total_girls]
})

fig2 = px.pie(
    gender_data,
    names="Gender",
    values="Students",
    hole=0.55,
    title="Boys vs Girls"
)

st.plotly_chart(fig2, use_container_width=True)

# Student Enrollment
st.subheader("📚 Student Enrollment Analysis")

student_cols = [
    "No of Students - Pre Primary",
    "No of Students - Primary",
    "No of Students - Middle",
    "No of Students - Secondary",
    "No of Students - Sr Secondary"
]

student_data = data[["District"] + student_cols].melt(
    id_vars="District",
    var_name="Education Level",
    value_name="Number of Students"
)

fig3 = px.bar(
    student_data,
    x="District",
    y="Number of Students",
    color="Education Level",
    barmode="stack",
    title="Students by Education Level"
)

st.plotly_chart(fig3, use_container_width=True)

# Examination Results
st.subheader("📊 Class X and XII Performance")

class_x = next(
    col for col in data.columns
    if "PASS PERCENTAGE IN CLASS X" in col
)

class_xii = next(
    col for col in data.columns
    if "PASS PERCENTAGE IN CLASS XII" in col
)
result_data = data[["District", class_x, class_xii]].melt(
    id_vars="District",
    var_name="Class",
    value_name="Pass Percentage"
)

fig4 = px.bar(
    result_data,
    x="District",
    y="Pass Percentage",
    color="Class",
    barmode="group",
    title="Class X vs Class XII Pass Percentage"
)

st.plotly_chart(fig4, use_container_width=True)

# Dataset
st.subheader("📋 District-wise Data Table")
st.dataframe(data, use_container_width=True)

# Download
csv = data.to_csv(index=False).encode("utf-8")

st.download_button(
    "⬇️ Download Dataset",
    data=csv,
    file_name="Education_Data.csv",
    mime="text/csv"
)

st.markdown("---")
st.caption("Education Analytics Dashboard | 2023–24")