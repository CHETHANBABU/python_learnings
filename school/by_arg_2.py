import sys
from models import Student

if len(sys.argv) != 2:
    print("Usage: python by_arg_2.py NAME,AGE,GRADE")
    sys.exit(1)

name, age, grade = sys.argv[1].split(",")
s = Student(name, int(age), grade)
print(s.introduce())