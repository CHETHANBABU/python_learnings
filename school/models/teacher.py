from .person import Person


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def get_role(self):
        return "Teacher"

    def introduce(self):
        return f"{super().introduce()} I teach {self.subject}."