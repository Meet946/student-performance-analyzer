import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page configuration
st.set_page_config(page_title="Student Performance Analyzer", layout="wide")

# Title
st.title("📊 Student Performance Analyzer")

# Load data
df = pd.read_csv("data/students_processed.csv")

st.markdown("Analyze student performance using attendance, study hours, and academic results.")

# Sidebar filters
st.sidebar.title("🔍 Filters")
st.sidebar.markdown("Use the filters below to explore the data.")


selected_class = st.sidebar.selectbox(
    "Select Class",
    options=["All"] + sorted(df["class"].unique().tolist())
)

selected_subject = st.sidebar.selectbox(
    "Select Subject",
    options=["All"] + sorted(df["subject"].unique().tolist())
)

selected_attendance = st.sidebar.selectbox(
    "Attendance Category",
    options=["All"] + sorted(df["attendance_category"].unique().tolist())
)

# Apply filters
filtered_df = df.copy()

if selected_class != "All":
    filtered_df = filtered_df[filtered_df["class"] == selected_class]

if selected_subject != "All":
    filtered_df = filtered_df[filtered_df["subject"] == selected_subject]

if selected_attendance != "All":
    filtered_df = filtered_df[filtered_df["attendance_category"] == selected_attendance]


st.subheader("📌 Key Performance Indicators")

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

kpi1.metric("Average Marks", round(filtered_df["total_marks_100"].mean(), 2))
kpi2.metric("Pass Rate (%)", round((filtered_df["pass_fail"] == "Pass").mean() * 100, 2))
kpi3.metric("Average Attendance (%)", round(filtered_df["attendance_pct"].mean(), 2))
kpi4.metric("Records", filtered_df.shape[0])


subject_avg = filtered_df.groupby("subject")["total_marks_100"].mean()

fig1 = plt.figure(figsize=(6, 4))
subject_avg.plot(kind="bar")
plt.xlabel("Subject")
plt.ylabel("Average Marks")
plt.title("Average Marks by Subject")


col1, col2 = st.columns(2)

with col1:
    st.subheader("📘 Subject-wise Average Marks")
    st.pyplot(fig1)


attendance_avg = filtered_df.groupby("attendance_category")["total_marks_100"].mean()

fig2 = plt.figure(figsize=(6, 4))
attendance_avg.plot(kind="bar")
plt.xlabel("Attendance Category")
plt.ylabel("Average Marks")
plt.title("Attendance Impact on Performance")



with col2:
    st.subheader("📊 Attendance vs Performance")
    st.pyplot(fig2)



left, center, right = st.columns([1, 2, 1])

with center:
    st.subheader("📈 Study Hours vs Total Marks")
    fig3 = plt.figure(figsize=(6, 4))
    plt.scatter(
        filtered_df["study_hours_week"],
        filtered_df["total_marks_100"],
        s=40,
        alpha=0.7
    )
    plt.xlabel("Study Hours per Week")
    plt.ylabel("Total Marks")
    plt.title("Study Hours vs Performance")
    st.pyplot(fig3)

st.subheader("🎓 Grade Distribution by Subject")

grade_table = pd.crosstab(filtered_df["subject"], filtered_df["grade_final"])

st.dataframe(grade_table)

st.subheader("📄 Sample Student Records")
st.dataframe(
    filtered_df.head(50).reset_index(drop=True),
    use_container_width=True
)

with st.expander("📄 View Raw Data"):
    st.dataframe(filtered_df.reset_index(drop=True))


st.markdown("---")
st.caption(
    "Built with Python, Pandas, Matplotlib, and Streamlit | Student Performance Analyzer Project"
)



