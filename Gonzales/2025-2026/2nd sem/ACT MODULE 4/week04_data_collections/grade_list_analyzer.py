grades_vldg = []

for i_vldg in range(5):
    grade = float(input(f"Enter grade {i_vldg + 1}: "))
    grades_vldg.append(grade)

average_grade_vldg = sum(grades_vldg) / len(grades_vldg)
highest_grade_vldg = max(grades_vldg)
lowest_grade_vldg = min(grades_vldg)

print("\nAverage Grade:", round(average_grade_vldg, 2))
print("Highest Grade:", highest_grade_vldg)
print("Lowest Grade:", lowest_grade_vldg)
