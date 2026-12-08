
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STUDENTS_FILE = os.path.join(BASE_DIR, "data", "students.json")


def load_students():
    """Load student records."""
    try:
        with open(STUDENTS_FILE, "r", encoding="utf-8") as file:
            students = json.load(file)
        return students if isinstance(students, list) else []
    except (FileNotFoundError, json.JSONDecodeError) as error:
        print(f"Could not load students: {error}")
        return []


def normalize(value):
    return str(value or "").strip().casefold()


def linear_search(students, search_value, field="student_id"):
    target = normalize(search_value)
    steps = []

    for index, student in enumerate(students):
        value = normalize(student.get(field, ""))
        found = value == target

        steps.append({
            "position": index,
            "student_id": student.get("student_id", "N/A"),
            "name": student.get("name", "N/A"),
            "value": value,
            "checked": True,
            "found": found,
            "action": "Match found!" if found
            else "No match. Check the next student."
        })

        if found:
            return {
                "student": student,
                "steps": steps,
                "algorithm": "Linear Search",
                "comparisons": len(steps)
            }

    return {
        "student": None,
        "steps": steps,
        "algorithm": "Linear Search",
        "comparisons": len(steps)
    }


def binary_search(students, search_value, field="student_id"):
    sorted_students = sorted(
        students,
        key=lambda student: normalize(student.get(field, ""))
    )

    target = normalize(search_value)
    low = 0
    high = len(sorted_students) - 1
    steps = []

    while low <= high:
        mid = (low + high) // 2
        student = sorted_students[mid]
        value = normalize(student.get(field, ""))

        if value == target:
            action = "Match found!"
        elif value < target:
            action = "Target is greater. Search the right half."
        else:
            action = "Target is smaller. Search the left half."

        steps.append({
            "position": mid,
            "student_id": student.get("student_id", "N/A"),
            "name": student.get("name", "N/A"),
            "value": value,
            "low": low,
            "high": high,
            "middle": mid,
            "checked": True,
            "found": value == target,
            "action": action
        })

        if value == target:
            return {
                "student": student,
                "steps": steps,
                "algorithm": "Binary Search",
                "comparisons": len(steps)
            }

        if value < target:
            low = mid + 1
        else:
            high = mid - 1

    return {
        "student": None,
        "steps": steps,
        "algorithm": "Binary Search",
        "comparisons": len(steps)
    }


def display_student(student):
    if student is None:
        print("Student not found.")
        return

    print("\nStudent found!")
    print("-------------------------")
    print("Student ID:", student.get("student_id", "N/A"))
    print("Name:", student.get("name", "N/A"))
    print("Instrument:", student.get("instrument", "N/A"))
    print("Registration Date:", student.get("registration_date", "N/A"))
    print("-------------------------")


def main():
    students = load_students()

    if not students:
        print("No student records available.")
        return

    while True:
        print("\n===== SMART MUSIC ACADEMY =====")
        print("1. Linear Search")
        print("2. Binary Search")
        print("3. Display All Students")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice in ("1", "2"):
            print("\nSearch by:")
            print("1. Student ID")
            print("2. Student Name")
            field_choice = input("Choose field: ").strip()

            if field_choice == "1":
                field = "student_id"
            elif field_choice == "2":
                field = "name"
            else:
                print("Invalid field choice.")
                continue

            search_value = input("Enter search value: ").strip()

            if not search_value:
                print("Please enter a search value.")
                continue

            if choice == "1":
                result = linear_search(students, search_value, field)
            else:
                result = binary_search(students, search_value, field)

            print("\nMethod:", result["algorithm"])
            print("Comparisons:", result["comparisons"])

            for number, step in enumerate(result["steps"], start=1):
                print(
                    f"Step {number}: {step['name']} "
                    f"({step['student_id']})"
                )
                print("Action:", step["action"])

            display_student(result["student"])

        elif choice == "3":
            print("\n===== REGISTERED STUDENTS =====")
            for student in students:
                display_student(student)

        elif choice == "4":
            print("Thank you for using Smart Music Academy!")
            break

        else:
            print("Invalid choice. Please select 1 to 4.")


if __name__ == "__main__":
    main()
