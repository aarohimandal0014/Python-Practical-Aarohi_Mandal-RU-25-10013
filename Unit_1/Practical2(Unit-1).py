# Question 2 (Immutable Student Gradebook Analytics - Tuples, Packing/Unpacking, Nested Loops & Formatting)
# Accept details for N students and store them as a nested tuple of tuples: (roll_no, name, (m1, m2, m3, m4)). Using tuple unpacking and loops, compute each student's total, percentage, and letter grade (A/B/C/D/F). Display the class topper, lowest scorer, subject-wise averages, count of students passing all subjects, and a ranked tuple of student names sorted by percentage using formatted output.

# Student Performance Analysis 

# Student Input
N = int(input("Enter number of students: "))

students = ()

for i in range(N):
    print("\nEnter details of Student", i + 1)

    roll_no = int(input("Enter Roll Number: "))
    name = input("Enter Name: ")

    m1 = float(input("Enter Marks in Subject 1: "))
    m2 = float(input("Enter Marks in Subject 2: "))
    m3 = float(input("Enter Marks in Subject 3: "))
    m4 = float(input("Enter Marks in Subject 4: "))

    # Nested Tuple
    student = (roll_no, name, (m1, m2, m3, m4))
    students += (student,)

# Student Result
results = ()

print("\n========== STUDENT RESULTS ==========")

for roll, name, marks in students:  # Tuple Unpacking

    total = sum(marks)
    percentage = total / 4

    # Letter Grade
    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    results += ((roll, name, total, percentage, grade),)

    print(f"\nRoll No: {roll}")
    print(f"Name: {name}")
    print(f"Total: {total}")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Grade: {grade}")

# Topper and Lowest Scorer
topper = max(results, key=lambda x: x[3])
lowest = min(results, key=lambda x: x[3])

print("\n========== CLASS PERFORMANCE ==========")

print("Class Topper:", topper[1])
print("Highest Percentage:", topper[3])

print("Lowest Scorer:", lowest[1])
print("Lowest Percentage:", lowest[3])

# Subject-wise Average
s1 = s2 = s3 = s4 = 0

for roll, name, marks in students:
    s1 += marks[0]
    s2 += marks[1]
    s3 += marks[2]
    s4 += marks[3]

print("\n========== SUBJECT AVERAGES ==========")
print("Subject 1:", s1 / N)
print("Subject 2:", s2 / N)
print("Subject 3:", s3 / N)
print("Subject 4:", s4 / N)

# Students Passing All Subjects
passing = 0

for roll, name, marks in students:
    if all(mark >= 40 for mark in marks):
        passing += 1

print("\nStudents Passing All Subjects:", passing)

# Ranking by Percentage
ranked = sorted(results, key=lambda x: x[3], reverse=True)

ranked_names = tuple(student[1] for student in ranked)

print("\n========== STUDENT RANKING ==========")

for i, student in enumerate(ranked, start=1):
    print(f"{i}. {student[1]} - {student[3]:.2f}%")

print("\nRanked Tuple:", ranked_names)

# OUTPUT

# Enter number of students: 3

# Enter details of Student 1
# Enter Roll Number: 1001
# Enter Name: Rahul
# Enter Marks in Subject 1: 68
# Enter Marks in Subject 2: 72
# Enter Marks in Subject 3: 62
# Enter Marks in Subject 4: 83

# Enter details of Student 2
# Enter Roll Number: 1002
# Enter Name: Riya
# Enter Marks in Subject 1: 98
# Enter Marks in Subject 2: 93
# Enter Marks in Subject 3: 82
# Enter Marks in Subject 4: 79

# Enter details of Student 3
# Enter Roll Number: 1003
# Enter Name: Aarav
# Enter Marks in Subject 1: 77
# Enter Marks in Subject 2: 81
# Enter Marks in Subject 3: 92
# Enter Marks in Subject 4: 68

# ========== STUDENT RESULTS ==========

# Roll No: 1001
# Name: Rahul
# Total: 285.0
# Percentage: 71.25%
# Grade: C

# Roll No: 1002
# Name: Riya
# Total: 352.0
# Percentage: 88.00%
# Grade: B

# Roll No: 1003
# Name: Aarav
# Total: 318.0
# Percentage: 79.50%
# Grade: B

# ========== CLASS PERFORMANCE ==========
# Class Topper: Riya
# Highest Percentage: 88.0
# Lowest Scorer: Rahul
# Lowest Percentage: 71.25

# ========== SUBJECT AVERAGES ==========
# Subject 1: 81.0
# Subject 2: 82.0
# Subject 3: 78.66666666666667
# Subject 4: 76.66666666666667

# Students Passing All Subjects: 3

# ========== STUDENT RANKING ==========
# 1. Riya - 88.00%
# 2. Aarav - 79.50%
# 3. Rahul - 71.25%

# Ranked Tuple: ('Riya', 'Aarav', 'Rahul')
