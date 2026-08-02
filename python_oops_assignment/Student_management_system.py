class Student:
    college_name = "Aditya Institute of Technology"
    total_students = 0
    PASS_MARK = 35
    MAX_SUBJECTS = 5

    # Constructor: initializes student details, marks dictionary and total student count
    def __init__(self, roll_number, name, branch):
        self._roll_number = roll_number
        self.name = name
        self._branch = branch
        self.__marks = {}
        Student.total_students += 1

    # Property: returns the student's roll number as a read-only value
    @property
    def roll_number(self):
        return self._roll_number

    # Property: calculates and returns the average marks of the student
    @property
    def average(self):
        if not self.__marks:
            return 0
        return sum(self.__marks.values())/len(self.__marks)

    # Property: calculates and returns the grade based on the student's average
    @property
    def grade(self):
        avg = self.average

        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >= 70:
            return "C"
        elif avg >= 60:
            return "D"
        else:
            return "F"

    # Adds marks for a subject after validating the mark and maximum subject limit
    def add_marks(self, subject, mark):
        if not isinstance(mark, (int, float)):
            raise TypeError(
                f"Blocked mark({mark}):Marks should be in int or float got {type(mark)}")
        if mark < 0 or mark > 100:
            raise ValueError(
                f"Blocked mark({mark}): Marks must be between 0 and 100 got {mark}")
        if (len(self.__marks) == 5):
            raise ValueError(f"You can add upto 5 subjects only")
        self.__marks[subject] = mark

    # Returns a copy of the student's marks dictionary to prevent direct modification
    def get_marks(self):
        return self.__marks.copy()

    # Checks whether the student has passed all subjects
    def has_passed(self):
        for sub, marks in self.__marks.items():
            if marks < Student.PASS_MARK:
                return False
        return True

    # Changes the student's branch and displays the branch change
    def change_branch(self, new_branch):
        print(f"{self.name} has changed from {self._branch} to {new_branch}")
        self._branch = new_branch

    # Class method: returns the total number of students created
    @classmethod
    def get_total_students(cls):
        return Student.total_students

    # Static method: checks whether the given mark is within the valid range
    @staticmethod
    def is_valid_mark(mark):
        if mark >= 0 and mark <= 100:
            return True
        return False

    # Returns a formatted string representation of the student object
    def __str__(self):
        return (
            f"Student[{self.roll_number}] {self.name} | Branch: {self._branch} | Avg: {self.average} | Grade: {self.grade}"
        )


# Main function: creates students and demonstrates all Student functionalities
def main():
    print("Aditya Institute of Technology")
    try:
        s1 = Student(101, "Varun Kumar", "CSE")
        s2 = Student(102, "Aravind sai Kumar", "CSE")
        print(f"Total students: {Student.total_students}")
        s1.add_marks("Maths", 92)
        s1.add_marks("Physics", 88)
        s1.add_marks("Chemistry", 76)
        s2.add_marks("Maths", 23)
        s2.add_marks("Chemistry", 83)
        print(s1)
        print(s2)
        print(f"s1 marks    : {s1.get_marks()}")
        print(f"s1 passed: {s1.has_passed()}")
        print(f"s2 passed: {s2.has_passed()}")
        s1.change_branch("IT")
        print(f"is_valid_mark(105): {Student.is_valid_mark(105)}")
        s1.add_marks("Sanskrit", 150)
    except (ValueError, TypeError) as err:
        print(err)

    try:
        s1.average = 110
    except AttributeError as err:
        print(err)

    try:
        s1.roll_number = 105
    except AttributeError as err:
        print(err)

    print(f"protected : {s1._branch}")
    d = s1.get_marks()
    print(f"private : {s1.get_marks()}")
    d['Maths'] = 10
    print("After Modification: ", s1.get_marks())


if __name__ == "__main__":
    main()
