students = {
    "Satyajit": 85,
    "Rahul": 90,
    "Priya": 78,
    "Amit": 88
}


name = input("Enter the student's name: ")


if name in students:
    print(name, "marks are:", students[name])
else:
    print("Student not found in the dictionary.")
