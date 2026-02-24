# Q6: Grade Calculator

marks = []
try:
    for i in range(5):
        m = float(input(f"Enter marks for subject {i+1}: "))
        marks.append(m)

    total = sum(marks)
    percentage = total / 5

    # Grade calculation
    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "F"

    result = "Pass" if all(m >= 40 for m in marks) else "Fail"

    print("Total:", total)
    print("Percentage:", percentage)
    print("Grade:", grade)
    print("Result:", result)

except:
    print("Invalid input!")