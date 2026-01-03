import pandas as pd

# Load dataset
df = pd.read_csv("data/students.csv")

print("Dataset loaded successfully")
print("Shape:", df.shape)

print("\nFirst 5 rows:")
print(df.head())

print("\nColumn information:")
print(df.info())

print("\nStatistical summary:")
print(df.describe())

# Average of midterms
df["avg_midterm_30"] = (df["midterm1_marks"] + df["midterm2_marks"]) / 2

# Convert to internal marks (out of 20)
df["internal_marks_20"] = ((df["avg_midterm_30"] / 30) * 20).round().astype(int)

# Total marks out of 100
df["total_marks_100"] = df["internal_marks_20"] + df["final_exam_marks_80"]
df["total_marks_100"] = df["total_marks_100"].clip(upper=100)

# Determine pass/fail status
df["pass_fail"] = df["total_marks_100"].apply(
    lambda x: "Pass" if x >= 40 else "Fail"
)

# Assign grades based on total marks
def calculate_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 40:
        return "D"
    else:
        return "F"

df["grade_final"] = df["total_marks_100"].apply(calculate_grade)

# Categorize attendance
def attendance_category(att):
    if att < 75:
        return "Low"
    elif att <= 85:
        return "Medium"
    else:
        return "High"

df["attendance_category"] = df["attendance_pct"].apply(attendance_category)


print("\nDerived columns preview:")
print(df[[
    "midterm1_marks",
    "midterm2_marks",
    "avg_midterm_30",
    "internal_marks_20",
    "final_exam_marks_80",
    "total_marks_100",
    "pass_fail",
    "grade_final",
    "attendance_category"
]].head())

# Save the updated dataset
df.to_csv("data/students_processed.csv", index=False)
print("\nProcessed dataset saved as data/students_processed.csv")







