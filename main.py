from result_system import *

name = input("Enter student name: ")
marks = []

n = int(input("Enter number of subjects: "))

for i in range(n):
    m = int(input(f"Enter marks for subject {i+1}: "))
    marks.append(m)

total = calculate_total(marks)
percentage = calculate_percentage(total, n)
grade = assign_grade(percentage)

print("\n----- RESULT -----")
print("Name:", name)
print("Total Marks:", total)
print("Percentage:", percentage)
print("Grade:", grade)