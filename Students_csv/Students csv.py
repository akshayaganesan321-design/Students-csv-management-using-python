import csv

def add_student():
    name = input("Enter name: ")
    maths = int(input("Maths marks: "))
    science = int(input("Science marks: "))
    english = int(input("English marks: "))

    with open("students.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, maths, science, english])

def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 50:
        return "C"
    else:
        return "D"

def generate_report():
    with open("students.csv", "r") as file:
        reader = csv.reader(file)
        next(reader)  # skip header

        for row in reader:
            name = row[0]
            marks = list(map(int, row[1:]))

            total = sum(marks)
            avg = total / len(marks)
            grade = calculate_grade(avg)

            print("\n--- Report ---")
            print("Name:", name)
            print("Total:", total)
            print("Average:", avg)
            print("Grade:", grade)


while True:
    print("\n1. Add Student")
    print("2. Generate Report")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        generate_report()
    elif choice == "3":
        break
    else:
        print("Invalid choice")
