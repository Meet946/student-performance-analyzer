import pandas as pd
import matplotlib.pyplot as plt

# Load the processed student data
df = pd.read_csv("data/students_processed.csv")

# Distribution of total marks
plt.figure()
plt.hist(df["total_marks_100"], bins=10)
plt.xlabel("Total Marks")
plt.ylabel("Number of Students")
plt.title("Distribution of Total Marks")
plt.show()

# Average marks by subject
subject_avg = df.groupby("subject")["total_marks_100"].mean()

# Bar plot of average marks by subject
plt.figure()
subject_avg.plot(kind="bar")
plt.xlabel("Subject")
plt.ylabel("Average Marks")
plt.title("Average Marks by Subject")
plt.show()

# Pass vs Fail distribution
pass_fail_counts = df["pass_fail"].value_counts()

# Bar plot of pass vs fail distribution
plt.figure()
pass_fail_counts.plot(kind="bar")
plt.xlabel("Result")
plt.ylabel("Number of Records")
plt.title("Pass vs Fail Distribution")
plt.show()

# Attendance vs Performance
attendance_avg = df.groupby("attendance_category")["total_marks_100"].mean()

# Bar plot of attendance vs performance
plt.figure()
attendance_avg.plot(kind="bar")
plt.xlabel("Attendance Category")
plt.ylabel("Average Marks")
plt.title("Attendance vs Performance")
plt.show()

# Study hours vs Total marks scatter plot
plt.figure()
plt.scatter(df["study_hours_week"], df["total_marks_100"])
plt.xlabel("Study Hours per Week")
plt.ylabel("Total Marks")
plt.title("Study Hours vs Total Marks")
plt.show()

# Assignments completed vs Performance
assign_avg = df.groupby("assignments_completed")["total_marks_100"].mean()

# Bar plot of assignments completed vs performance
plt.figure()
assign_avg.plot(kind="bar")
plt.xlabel("Assignments Completed")
plt.ylabel("Average Marks")
plt.title("Assignments Completed vs Performance")
plt.show()

# Grade distribution by subject
grade_subject = pd.crosstab(df["subject"], df["grade_final"])

# Bar plot of grade distribution by subject
plt.figure()
grade_subject.plot(kind="bar")
plt.xlabel("Subject")
plt.ylabel("Count")
plt.title("Grade Distribution by Subject")
plt.show()

