# Build a small Shape Management System using abstraction:
# Create an abstract Shape parent class using ABC and @abstractmethod.
# Shape must have an abstract area() method that every child class must implement.
# Create three children — Circle, Rectangle, and Triangle —
# each implementing area() with its own formula.
# Add a normal display() method in Shape that prints
# "This is a shape".
# Create objects of Circle, Rectangle, and Triangle and print their areas.
# Store all three objects in a list and use a loop to call
# area() and display() on each object.

# Then answer in a comment:
# 1. Why is Shape made an abstract class?
# 2. Why can't we directly create an object of Shape?
# 3. Which method is abstract and which method is concrete?
# 4. How does abstraction help in this program?
# 5. What would happen if a child class did not implement area()?

from abc import ABC, abstractmethod

# Create an abstract parent class


class Shape(ABC):

    # Abstract method: every child class must implement area()
    @abstractmethod
    def area(self):
        pass

    # Concrete method: normal method with an implementation
    def display(self):
        print("This is a shape")


# Circle inherits from Shape
class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    # Implementing the abstract area() method
    def area(self):
        return 3.142 * self.radius * self.radius


# Rectangle inherits from Shape
class Rectangle(Shape):

    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    # Implementing the abstract area() method
    def area(self):
        return self.length * self.breadth


# Triangle inherits from Shape
class Triangle(Shape):

    def __init__(self, base, height):
        self.base = base
        self.height = height

    # Implementing the abstract area() method
    def area(self):
        return 0.5 * self.base * self.height


# Create objects of all three child classes
shapes = [
    Circle(5),
    Rectangle(5, 4),
    Triangle(10, 20)
]


# Call the common methods using the parent interface
for s in shapes:
    s.display()
    print(f"Area = {s.area()}")


# Answers:
#
# 1. Why is Shape made an abstract class?
# Shape is made abstract because every shape must have an area()
# method, but the implementation of area() is different for
# different shapes.
#
# 2. Why can't we directly create an object of Shape?
# Shape contains an abstract method area(), so Python does not
# allow us to create an object of Shape until all abstract
# methods are implemented.
#
# 3. Which method is abstract and which method is concrete?
# area() is the abstract method because it is decorated with
# @abstractmethod.
#
# display() is a concrete method because it has a normal
# implementation and is not decorated with @abstractmethod.
#
# 4. How does abstraction help in this program?
# Abstraction hides the implementation details of calculating
# the area and provides a common interface called area().
# Each child class decides how its own area is calculated.
#
# 5. What would happen if a child class did not implement area()?
# That child class would remain abstract, and Python would raise
# a TypeError when we tried to create an object of that class.
