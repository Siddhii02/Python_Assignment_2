# 2 Student Grades
# Create a dictionary where the keys are student names and the values are their grades. Allow the user to:
# Add a new student and grade.
# Update an existing student’s grade.
# Print all student grades.
students={
    "Anne":"A",
    "John":"B",
    "Jul":"C"
}
while True:
    print("\nOptions:")
    print("1. Add a new student")
    print("2. Update an existing student's grade")
    print("3. Print all student grades")
    print("4. Exit")

    choice=input("Enter your choice: ")

    if choice == '1':
        name=input("Enter student name: ")
        grade=input("Enter grade: ")
        students[name]=grade
        print(f"{name} adeed with grade {grade}")

    elif choice=='2':
        name=input("Enter the name to update: ")
        if name in students:
            grade=input("enter new great: ")
            students[name]=grade
            print(f"{name} adeed with grade {grade}")
        else:
            print("Student not found !!")
    
    elif choice=='3':
        print("\nAll student grades")
        for name,grade in students.items():
            print(f"{name}: {grade}")

    elif choice == "4":
        print("Exiting program...")
        break

    else:print("Invalid choice! Please try again.")