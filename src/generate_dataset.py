import pandas as pd
import random

random.seed(42)

records = []

classes = ['10A', '10B', '10C']
subjects = ['Math', 'Science', 'English']
genders = ['Male', 'Female']
previous_grades = ['A', 'B', 'C', 'D']

num_students = 100

for i in range(1, num_students + 1):
    student_id = f"S{i:03}"
    student_class = random.choice(classes)
    gender = random.choice(genders)
    
    attendance = random.randint(60, 100)
    study_hours = random.randint(2, 20)
    assignments = random.randint(3, 10)
    prev_grade = random.choice(previous_grades)

    for subject in subjects:
        # Midterms (out of 30)
        mid1 = random.randint(10, 30)
        mid2 = random.randint(10, 30)

        # Average of midterms
        avg_mid = (mid1 + mid2) / 2

        # Final exam (out of 80)
        final_80 = random.randint(25, 80)

        records.append({
            "student_id": student_id,
            "class": student_class,
            "gender": gender,
            "subject": subject,
            "midterm1_marks": mid1,
            "midterm2_marks": mid2,
            "final_exam_marks_80": final_80,
            "attendance_pct": attendance,
            "study_hours_week": study_hours,
            "assignments_completed": assignments,
            "previous_grade": prev_grade
        })

df = pd.DataFrame(records)
df.to_csv("data/students.csv", index=False)

print("✅ Dataset created with realistic marking scheme")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])
