from models import Person, Student, Teacher

p = Person("Guest", 40)
s = Student("Asha", 15, 10)
t = Teacher("Mr. Rao", 38, "Maths")

s.add_marks("Maths", 90)
s.add_marks("Science", 80)

print(p.introduce())
print(s.introduce())
print(t.introduce())
print(f"Average: {s.average()}")

print(s)    # uses Person.__str__ with Student's get_role()
print(t)

# polymorphism: same method call, different behavior per class
for person in [p, s, t]:
    print(person.get_role())

# checking relationships
print(isinstance(s, Student))     # True
print(isinstance(s, Person))      # True  (a Student is a Person)
print(isinstance(p, Student))     # False
print(issubclass(Teacher, Person))  # True