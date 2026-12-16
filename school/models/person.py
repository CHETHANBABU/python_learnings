class Person:
    def __init__(self, name, age):
        self.name = name              # public
        self._age = age               # protected
        self.__id = id(self)          # private

    def introduce(self):
        return f"Hi, I'm {self.name} and I'm {self._age} years old."

    def get_role(self):
        return "Person"

    def __str__(self):
        return f"{self.get_role()}: {self.name}"