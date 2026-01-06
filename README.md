📊 Student Performance Analyzer

An end-to-end Data Analysis and Visualization project that analyzes student academic performance using Python.
The project includes data generation, preprocessing, exploratory data analysis (EDA), and an interactive dashboard built with Streamlit.

🚀 Project Overview

The Student Performance Analyzer helps identify patterns and trends in student performance by analyzing:

Exam marks

Attendance

Study hours

Assignment completion

It answers real-world academic questions such as:

Which subject is most difficult?

Does attendance affect performance?

Do study hours and assignments improve marks?

🧠 Key Features

📌 Synthetic but realistic academic dataset

🧹 Clean separation of raw and derived data

📈 Exploratory Data Analysis (EDA) using Pandas & Matplotlib

🎓 Subject-wise grades and performance insights

📊 Interactive Streamlit dashboard with filters

🔍 KPIs like average marks, pass rate, attendance

🧠 ML-ready dataset design (future scope)

🗂️ Project Structure
student-performance-analyzer/
│
├── data/
│   ├── students.csv              # Raw dataset
│   └── students_processed.csv    # Processed dataset (derived features)
│
├── src/
│   ├── generate_dataset.py       # Dataset generation
│   ├── analysis.py               # Data preprocessing & feature engineering
│   └── visuals.py                # Exploratory visualizations
│
├── app/
│   └── streamlit_app.py           # Streamlit dashboard
│
├── .gitignore
├── README.md
└── requirements.txt

🧪 Dataset Description
Raw Dataset (students.csv)

student_id

class

gender

subject

midterm1_marks (out of 30)

midterm2_marks (out of 30)

final_exam_marks_80 (out of 80)

attendance_pct

study_hours_week

assignments_completed

previous_grade

Derived Columns (created during analysis)

internal_marks_20

total_marks_100

pass_fail

grade_final

attendance_category

📌 Best Practice Followed:
Raw data is never modified; all derived metrics are computed during analysis.

📊 Exploratory Data Analysis (EDA)

EDA includes:

Overall marks distribution

Subject-wise average performance

Attendance vs performance analysis

Study hours vs total marks

Assignments vs performance

Grade distribution using groupby() and crosstab()

🖥️ Interactive Dashboard (Streamlit)

The Streamlit dashboard allows users to:

Filter data by class, subject, and attendance category

View KPIs like average marks and pass rate

Analyze trends using bar charts and scatter plots

Explore grade distributions interactively

Run the Dashboard:
streamlit run app/streamlit_app.py

🛠️ Technologies Used

Python

Pandas – Data manipulation

Matplotlib – Visualization

Streamlit – Interactive dashboard

Git & GitHub – Version control

🚀 Future Enhancements

Add Machine Learning models to predict performance

Deploy dashboard on Streamlit Cloud

Add authentication & role-based views

Export analytical reports

👤 Author

Meet Modi
B.Tech Computer Engineering
Aspiring Data Analyst / Data Scientist
