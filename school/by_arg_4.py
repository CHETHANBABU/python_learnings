import argparse

from models import Person, Student, Teacher

ROLES = ["person", "student", "teacher"]

def ask(prompt, cast=str):
    """Keep asking until the input is valid."""
    while True:
        value = input(f"{prompt}: ").strip()
        if not value:
            print("  Value cannot be empty.")
            continue
        try:
            return cast(value)
        except ValueError:
            print(f"  Invalid input, expected {cast.__name__}.")

def ask_role():
    """Ask for a role by name or by number."""
    print("Select a role:")
    for i, role in enumerate(ROLES, start=1):
        print(f"  {i}. {role}")
    while True:
        choice = input("Role: ").strip().lower()
        if choice in ROLES:
            return choice
        if choice.isdigit() and 1 <= int(choice) <= len(ROLES):
            return ROLES[int(choice) - 1]
        print(f"  Choose one of: {', '.join(ROLES)} (or 1-{len(ROLES)}).")


def main():
    parser = argparse.ArgumentParser(description="School model demo")
    parser.add_argument("role", nargs="?", type=str.lower, choices=ROLES,
                        help="person, student or teacher (asked if omitted)")
    parser.add_argument("name", nargs="?", help="name (asked if omitted)")
    parser.add_argument("age", nargs="?", type=int, help="age (asked if omitted)")
    parser.add_argument("extra", nargs="?",
                        help="grade for student, subject for teacher (asked if omitted)")
    args = parser.parse_args()

    # common fields for every role
    role = args.role or ask_role()
    name = args.name or ask("Name")
    age = args.age if args.age is not None else ask("Age", int)

    if role == "person":
        obj = Person(name, age)

    elif role == "student":
        grade = args.extra or ask("Grade")
        obj = Student(name, age, grade)

    else:  # teacher
        subject = args.extra or ask("Subject")
        obj = Teacher(name, age, subject)

    print(obj.introduce())
    print(obj)


if __name__ == "__main__":
    main()