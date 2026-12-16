from .person import Person


class Student(Person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)   # run the parent's __init__
        self.grade = grade
        self.marks = {}

    def add_marks(self, subject, score):
        self.marks[subject] = score

    def average(self):
        if not self.marks:
            return 0
        return sum(self.marks.values()) / len(self.marks)

    def get_role(self):               # overrides the parent's method
        return "Student"

    def introduce(self):              # extends the parent's method
        base = super().introduce()
        return f"{base} I'm in grade {self.grade}."