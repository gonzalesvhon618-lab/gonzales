students_vldg = []
for i_vldg in range(5):
    name_vldg = input(f"Enter student name {i_vldg + 1}: ")
    students_vldg.append(name_vldg)

print("\nStudent List")
for student_vldg in students_vldg:
    print(student_vldg)
