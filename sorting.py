
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data", "students.json")


def load_students():
    """Load student records from the JSON file."""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            students = json.load(file)

        return students if isinstance(students, list) else []

    except (FileNotFoundError, json.JSONDecodeError):
        return []


def merge_sort(records, key):
    """Sort student records using Merge Sort."""
    if len(records) <= 1:
        return records[:]

    middle = len(records) // 2

    left = merge_sort(records[:middle], key)
    right = merge_sort(records[middle:], key)

    return merge(left, right, key)


def merge(left, right, key):
    """Merge two sorted lists."""
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        left_value = str(left[i].get(key, "")).casefold()
        right_value = str(right[j].get(key, "")).casefold()

        if left_value <= right_value:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def merge_sort_with_steps(records, key):
    """
    Perform Merge Sort and return both the sorted records
    and a trace of the splitting, comparisons and merging.
    """
    steps = []

    def sort(items):
        if len(items) <= 1:
            if items:
                steps.append({
                    "type": "single",
                    "items": items[:],
                    "message": "Single-element group; no further splitting needed."
                })
            return items[:]

        middle = len(items) // 2
        left_items = items[:middle]
        right_items = items[middle:]

        steps.append({
            "type": "split",
            "items": items[:],
            "left": left_items[:],
            "right": right_items[:],
            "message": "Divide the list into two halves."
        })

        left = sort(left_items)
        right = sort(right_items)

        merged = []
        i = 0
        j = 0

        while i < len(left) and j < len(right):
            left_value = str(left[i].get(key, "")).casefold()
            right_value = str(right[j].get(key, "")).casefold()

            steps.append({
                "type": "compare",
                "left_value": left_value,
                "right_value": right_value,
                "message": (
                    f'Compare "{left_value}" and "{right_value}".'
                )
            })

            if left_value <= right_value:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1

        merged.extend(left[i:])
        merged.extend(right[j:])

        steps.append({
            "type": "merge",
            "items": merged[:],
            "message": "Combine the groups in sorted order."
        })

        return merged

    sorted_records = sort(records[:])

    return {
        "sorted": sorted_records,
        "steps": steps,
        "algorithm": "Merge Sort",
        "field": key
    }


if __name__ == "__main__":
    students = load_students()

    if not students:
        print("No student records found.")
    else:
        for field, title in [
            ("name", "Name"),
            ("student_id", "Student ID")
        ]:
            result = merge_sort_with_steps(students, field)

            print(f"\nStudents sorted by {title}:")
            for student in result["sorted"]:
                print(student)

            print(f"\nMerge Sort steps by {title}:")
            for number, step in enumerate(result["steps"], start=1):
                print(f"Step {number}: {step['message']}")