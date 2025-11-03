# grade_calculator.py

# Function to calculate grade based on mark
def calculate_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "F"

# Lists of student names and marks
students = ["Alice", "Bob", "Charlie", "David", "Eve"]
marks = [95, 82, 67, 74, 89]

# Print the grades using a for loop
print("Student Grades")
print("-" * 25)

for i in range(len(students)):
    grade = calculate_grade(marks[i])
    print(f"{students[i]}: {marks[i]} – Grade {grade}")
