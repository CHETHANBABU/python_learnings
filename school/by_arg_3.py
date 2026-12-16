import argparse

from models import Person, Student, Teacher


def build_parser():
    parser = argparse.ArgumentParser(description="School model demo")
    sub = parser.add_subparsers(dest="role", required=True)

    # python main.py person NAME AGE
    p = sub.add_parser("person", help="create a person")
    p.add_argument("name")
    p.add_argument("age", type=int)

    # python main.py student NAME AGE GRADE [--marks Maths=90 Science=80]
    s = sub.add_parser("student", help="create a student")
    s.add_argument("name")
    s.add_argument("age", type=int)
    s.add_argument("grade", type=int)
    s.add_argument("--marks", nargs="*", default=[], metavar="SUBJECT=SCORE",
                   help="e.g. Maths=90 Science=80")

    # python main.py teacher NAME AGE SUBJECT
    t = sub.add_parser("teacher", help="create a teacher")
    t.add_argument("name")
    t.add_argument("age", type=int)
    t.add_argument("subject")

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    if args.role == "person":
        obj = Person(args.name, args.age)

    elif args.role == "student":
        obj = Student(args.name, args.age, args.grade)
        for item in args.marks:
            try:
                subject, score = item.split("=", 1)
                obj.add_marks(subject, float(score))
            except ValueError:
                parser.error(f"Invalid mark '{item}'. Use SUBJECT=SCORE, e.g. Maths=90")

    else:  # teacher
        obj = Teacher(args.name, args.age, args.subject)

    print(obj.introduce())
    print(obj)

    if args.role == "student":
        print("Marks:", obj.marks)
        print("Average:", obj.average())


if __name__ == "__main__":
    main()