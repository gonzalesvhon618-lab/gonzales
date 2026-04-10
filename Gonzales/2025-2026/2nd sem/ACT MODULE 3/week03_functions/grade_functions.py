def calculate_average_vldg(grades):
    return sum(grades) / len(grades)


def get_remark_vldg(averagegrade_vldg):
    if averagegrade_vldg >= 90:
        return "Excellent"
    elif averagegrade_vldg >= 85:
        return "Very Good"
    elif averagegrade_vldg >= 80:
        return "Good"
    elif averagegrade_vldg >= 75:
        return "Fair"
    else:
        return "Failed"


grade1_vldg = float(input("Enter grade for Subject 1: "))
grade2_vldg = float(input("Enter grade for Subject 2: "))
grade3_vldg = float(input("Enter grade for Subject 3: "))

average_grade_vldg = calculate_average_vldg([grade1_vldg, grade2_vldg, grade3_vldg])
remark_vldg = get_remark_vldg(average_grade_vldg)

print("\n----- GRADE PROCESSOR -----")
print("Average Grade:", round(average_grade_vldg, 2))
print("Remark:", remark_vldg)
