print("Welcome to the Student Grade Manager!")

students = []


# Calculate the grade mark based on the numeric mark

def calculate_grade_mark(mark):
    if 90 <= mark <= 100:
        return 'A'
    elif 80 <= mark < 89:
        return 'B'
    elif 70 <= mark < 79:
        return 'C'
    elif 60 <= mark < 69:
        return 'D'
    else:
        return 'E'

def add_student():
    name = input("Enter student name: ").strip()

    if not name:
        print("Student name cannot be empty.")
        return
    try:
        mark = float(input("Enter student mark: "))
        if mark < 0 or mark > 100:
            print("Mark must be between 0 and 100.")
            return
    except ValueError:
        print("Invalid input. Please enter a valid numeric mark.")
        return

    grade_mark = calculate_grade_mark(mark)

    students.append({
        'name': name,
        'mark': mark,
        'grade': grade_mark
    })

    print(f"Student {name} added successfully!")

def display_students():
          
    if not students:
        print("\nNo student records found!")
        return

    print("\n" + "=" * 40)
    print(f"{'Name':<20}{'Mark':<12}{'Grade':<10}")
    print("-" * 39)

    for student in students:
        print(
            f"{student['name']:<20}"
            f"{student['mark']:<12.1f}"
            f"{student['grade']:<10}"
        )
        print("-" * 40)

    marks = [student["mark"] for student in students]

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)


    print(f"Class Average : {average:.1f}")
    print(f"Highest Mark  : {highest:.1f}")
    print(f"Lowest Mark   : {lowest:.1f}")
    print("=" * 40)

while True:

        print("\n===== STUDENT GRADE MANAGER =====")
        print("1. Add Student")
        print("2. Show Students")
        print("3. Quit")

        choice = input("Enter your choice: ")
        
        if choice == "1":
            add_student()

        elif choice == "2":
            display_students()

        elif choice == "3":
            print("Thank you for using Grade Manager!")
            break

        else:
            print("Invalid choice! Please select 1, 2, or 3.")







# # Calculate the grade mark based on the numeric mark

# def calculate_grade_mark(mark):
#     if 90 <= mark <= 100:
#         return 'A'
#     elif 80 <= mark < 89:
#         return 'B'
#     elif 70 <= mark < 79:
#         return 'C'
#     elif 60 <= mark < 69:
#         return 'D'
#     else:
#         return 'E'

# def add_student():
#     name = input("Enter student name: ").strip()

#     if not name:
#         print("Student name cannot be empty.")
#         return
#     try:
#         mark = float(input("Enter student mark: "))
#         if mark < 0 or mark > 100:
#             print("Mark must be between 0 and 100.")
#             return
#     except ValueError:
#         print("Invalid input. Please enter a valid numeric mark.")
#         return

#     grade_mark = calculate_grade_mark(mark)

#     students.append({
#         'name': name,
#         'mark': mark,
#         'grade_mark': grade_mark
#     })

#     print(f"Student {name} added successfully!")


#     def display_students():
          
#           if not students:
#             print("\nNo student records found!")
#             return

#             print("\n" + "=" * 45)
#             print(f"{'Name':<20}{'Mark':<12}{'Grade':<10}")
#             print("-" * 45)

#             for student in students:
#                 print(
#                     f"{student['name']:<20}"
#                     f"{student['mark']:<12.1f}"
#                     f"{student['grade']:<10}"
#                 )
#                 print("-" * 45)

#             marks = [student["mark"] for student in students]

#             average = sum(marks) / len(marks)
#             highest = max(marks)
#             lowest = min(marks)


#             print(f"Class Average : {average:.1f}")
#             print(f"Highest Mark  : {highest:.1f}")
#             print(f"Lowest Mark   : {lowest:.1f}")
#             print("=" * 45)

#             # Main menu loop
#     while True:

#         print("\n===== STUDENT GRADE MANAGER =====")
#         print("1. Add Student")
#         print("2. Show Students")
#         print("3. Quit")

        # choice = input("Enter your choice: ").strip()

        # if choice == "1":
        #     add_student()

        # elif choice == "2":
        #     show_students()

        # elif choice == "3":
        #     print("Thank you for using Grade Manager!")
        #     break

        # else:
        #     print("Invalid choice! Please select 1, 2, or 3.")

