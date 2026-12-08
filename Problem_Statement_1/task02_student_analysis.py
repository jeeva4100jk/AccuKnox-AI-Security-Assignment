import matplotlib.pyplot as plt
import requests

students_url = "https://6b17e810130972d84bdcb835.mockapi.io/students"
response = requests.get(students_url)
print(response.status_code)

students = response.json()

# Calculate average marks
total_marks = sum(student["marks"] for student in students)
average_marks = total_marks / len(students)

print("Total Marks:", total_marks)
print("Average Marks:", average_marks)

# Chart
names = [student["name"] for student in students]
marks = [student["marks"] for student in students]

plt.bar(names, marks)
plt.xlabel("Student Names")
plt.ylabel("Marks")
plt.title("Student Marks Analysis")

plt.show()