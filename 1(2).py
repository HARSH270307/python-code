students = {}

while True:
    print("\n--- Student Data Entry ---")
    choice = input("Enter '1' to add a student, '0' to exit: ")

    if choice == "0":
     break
    elif choice == "1":
         name = input("Enter student name: ")

    subjects = {}
    num_subjects = int(input(f"How many subjects for {name}? "))

    total_marks = 0

    for i in range(num_subjects):
            while True:
                subject = input("  Enter subject name: ")
                marks = float(input(f"  Enter marks for {subject}: "))
                
                
                if 0 <= marks <= 100:
                      students[i] = marks
                      break
                else:
                    print("Invalid marks! Enter between 0 and 100.") 
            else:
                   print("Please enter numbers only.")
            subjects[subject] = marks
            total_marks += marks
            percentage = total_marks / num_subjects
            students[name] = {
            "subjects": subjects,
            "total": total_marks,
            "percentage": percentage,
        }
else:
        print("Invalid input. Please enter '1' or '0'.")

print("\n===== Students Report =====")
for name, data in students.items():
    print(f"\nStudent: {name}")
    print("==========================")
for subject, marks in data["subjects"].items():
    print(f"  {subject}: {marks}")
    print("==========================")
    print(f"  Total Marks: {data['total']}")
    print(f"  Percentage: {data['percentage']:.2f}%")
    print("==========================")

