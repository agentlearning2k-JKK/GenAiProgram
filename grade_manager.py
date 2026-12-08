# grade_manager.py

students = []  # List of dicts: [{"name": "Priya", "mark": 92.0, "grade": "A"}, ...]


def get_grade(mark: float) -> str:
    """Convert a 0-100 mark into a letter grade (A through E)."""
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


def add_student() -> None:
    """Prompt for a student's name and mark, validate both, and store them."""
    while True:
        name = input("Enter student name: ").strip()
        if not name:
            print("  -> Name cannot be blank. Please try again.")
            continue
        if any(char.isdigit() for char in name):
            print("  -> Name should not contain numbers. Please try again.")
            continue
        break

    name = name.title()

    # Handle duplicate student names intentionally
    if any(s["name"] == name for s in students):
        choice = input(f"  -> A student named '{name}' already exists. Add anyway? (y/n): ").strip().lower()
        if choice != "y":
            print("  -> Cancelled adding duplicate student.")
            return

    while True:
        raw_mark = input(f"Enter mark for {name} (0-100): ").strip()
        if not raw_mark:
            print("  -> Mark cannot be blank. Please enter a number.")
            continue
        try:
            mark = float(raw_mark)
        except ValueError:
            print(f"  -> '{raw_mark}' is not a valid number. Please enter a mark between 0 and 100.")
            continue

        # Block NaN, infinity, and out-of-range numbers
        if not (0 <= mark <= 100):
            print("  -> Mark must be between 0 and 100.")
            continue

        break

    grade = get_grade(mark)
    students.append({"name": name, "mark": mark, "grade": grade})
    print(f"  -> Added {name} (Mark: {mark:g}, Grade: {grade}).")


def show_results() -> None:
    """Print an aligned table of all students plus average, highest, and lowest marks."""
    if not students:
        print("\nNo students added yet. Choose 'Add' first.")
        return

    print("\n" + "-" * 32)
    print(f"{'Name':<14} {'Mark':<8} {'Grade'}")
    print("-" * 32)

    for s in students:
        print(f"{s['name']:<14} {s['mark']:<8g} {s['grade']}")

    print("-" * 32)

    marks = [s["mark"] for s in students]
    avg_mark = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print(f"Average: {avg_mark:.1f}   Highest: {highest:g}   Lowest: {lowest:g}\n")


def main() -> None:
    while True:
        print("\n--- Student Grade Manager ---")
        print("1. Add student")
        print("2. Show results")
        print("3. Quit")

        choice = input("Choose an option (1-3): ").strip().lower()

        if choice in ("1", "add"):
            add_student()
        elif choice in ("2", "show"):
            show_results()
        elif choice in ("3", "quit", "exit"):
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()