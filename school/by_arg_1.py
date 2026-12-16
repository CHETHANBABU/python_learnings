import sys
from models import Student

# python main.py Asha 15 10
name = sys.argv[1]
age = int(sys.argv[2])      # arguments always arrive as strings
grade = int(sys.argv[3])

s = Student(name, age, grade)
print(s.introduce())