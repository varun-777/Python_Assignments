# Access specifiers

class Student:
    def __init__(self, name, id):
        self.name = name
        self._id = id

    def display(self):
        print(f"Hi all My name is {self.name}")
        print(f"MY id is {self._id}")


s = Student("Varun", 477)
s.display()


class Trainer(Student):
    def __init__(self, trainer, empid):
        self.trainer = trainer
        self.__empid = empid

    def show(self):
        print(
            f"Trainer name is: {self.trainer} and student id(protected): {s._id}")


t = Trainer("Subbu", 101)
t.show()
