student_name_vldg = input("Enter student name: ")

grade1_vldg = float(input("Enter grade for Subject 1: "))
grade2_vldg = float(input("Enter grade for Subject 2: "))
grade3_vldg = float(input("Enter grade for Subject 3: "))

average_grade_vldg = (grade1_vldg + grade2_vldg + grade3_vldg) / 3

if average_grade_vldg >= 90:
    remark_vldg = "Excellent"
elif average_grade_vldg >= 85:
    remark_vldg = "Very Good"
elif average_grade_vldg >= 80:
    remark_vldg = "Good"
elif average_grade_vldg >= 75:
    remark_vldg = "Fair"
else:
    remark_vldg = "Failed"

print("\n----- STUDENT GRADE ANALYZER -----")
print("Student Name:", student_name_vldg)
print("Average Grade:", round(average_grade_vldg, 2))
print("Remark:", remark_vldg)
