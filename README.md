# 📊 Student Performance Analyzer

An end-to-end **Data Analysis and Visualization project** that analyzes student academic performance using Python.  
The project includes **data generation, preprocessing, exploratory data analysis (EDA), and an interactive dashboard built with Streamlit**.

---

## 🚀 Project Overview

The **Student Performance Analyzer** helps identify patterns and trends in student performance by analyzing:
- Exam marks
- Attendance
- Study hours
- Assignment completion

It answers real-world academic questions such as:
- Which subject is most difficult?
- Does attendance affect performance?
- Do study hours and assignments improve marks?

---

## 🧠 Key Features

- 📌 Synthetic but **realistic academic dataset**
- 🧹 Clean separation of **raw and derived data**
- 📈 Exploratory Data Analysis (EDA)
- 🎓 Subject-wise grades and performance insights
- 📊 Interactive **Streamlit dashboard**
- 🔍 KPIs like average marks and pass rate
- 🧠 ML-ready dataset design (future scope)

---

## 🗂️ Project Structure

```text
student-performance-analyzer/
│
├── data/
│   ├── students.csv
│   └── students_processed.csv
│
├── src/
│   ├── generate_dataset.py
│   ├── analysis.py
│   └── visuals.py
│
├── app/
│   └── streamlit_app.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## 🧪 Dataset Description

The project uses a **synthetic but realistic academic dataset** generated using Python.  
The dataset is designed following **data science best practices**, with a clear separation between **raw data** and **derived features**.

---

### 📄 Raw Dataset (`students.csv`)

The raw dataset contains **factual academic and behavioral data only**.

**Columns:**

- `student_id` – Unique identifier for each student  
- `class` – Class/section of the student  
- `gender` – Gender of the student  
- `subject` – Subject name (Math, Science, English)  
- `midterm1_marks` – Marks obtained in Midterm 1 (out of 30)  
- `midterm2_marks` – Marks obtained in Midterm 2 (out of 30)  
- `final_exam_marks_80` – Final exam marks (out of 80)  
- `attendance_pct` – Attendance percentage  
- `study_hours_week` – Average self-study hours per week  
- `assignments_completed` – Number of assignments completed  
- `previous_grade` – Previous academic grade  

📌 **Note:**  
The raw dataset does **not** contain calculated or business-logic values.

---

### ⚙️ Derived Dataset (`students_processed.csv`)

Derived columns are created **during the analysis phase** using Pandas, without modifying the raw dataset.

**Derived Columns:**

- `avg_midterm` – Average of two midterm exams  
- `internal_marks_20` – Internal marks converted to 20  
- `total_marks_100` – Total marks (Internal + Final Exam)  
- `pass_fail` – Pass/Fail status based on total marks  
- `grade_final` – Subject-wise grade  
- `attendance_category` – Attendance grouped into Low / Medium / High  

📌 **Best Practice Followed:**  
Raw data remains unchanged; all transformations are applied programmatically.

---

## 📊 Exploratory Data Analysis (EDA)

Exploratory Data Analysis was performed to understand trends and patterns in student performance.

**Key Analyses:**
- Distribution of total marks  
- Subject-wise average performance  
- Pass vs fail ratio  
- Attendance vs academic performance  
- Study hours vs total marks  
- Assignment completion vs performance  
- Grade distribution using `groupby()` and `crosstab()`  

EDA helps identify **key academic and behavioral factors** affecting performance.

---

## 🖥️ Interactive Dashboard (Streamlit)

An interactive dashboard was built using **Streamlit** to visualize insights dynamically.

**Dashboard Features:**
- Filters by class, subject, and attendance category  
- Key Performance Indicators (KPIs):
  - Average marks  
  - Pass rate  
  - Attendance percentage  
- Interactive charts and tables  
- Clean and responsive UI  

### ▶️ Run the Dashboard

```bash
streamlit run app/streamlit_app.py
```

---

## 🛠️ Technologies Used

-Python
- Pandas – Data manipulation and aggregation
- Matplotlib – Data visualization
- Streamlit – Interactive dashboard
- Git & GitHub – Version control

### 👤 Author

- Meet Modi
- B.Tech Computer Engineering
- Aspiring Data Analyst / Data Scientist

