class Employee:
    company_name = "TechCorp Solutions"
    total_employees = 0
    pf_percentage = 12.0
    MIN_SALARY = 15000
    MAX_SALARY = 500000

    # Constructor: initializes employee details and validates the salary
    def __init__(self, emp_id, name, department, salary):
        self._emp_id = emp_id          # Protected attribute
        self.name = name               # Public attribute
        self._department = department  # Protected attribute
        self._salary = 0               # Protected backing attribute
        self.__pan_number = "ABCDE1234F"  # Private attribute
        self.salary = salary

        Employee.total_employees += 1

    # Property: returns the employee ID as a read-only value
    @property
    def emp_id(self):
        return self._emp_id

    # Property: returns the current salary
    @property
    def salary(self):
        return self._salary

    # Setter: validates the salary and updates the protected salary attribute
    @salary.setter
    def salary(self, value):
        if not isinstance(value, (int, float)):
            raise TypeError("Salary must be a number")

        if value < Employee.MIN_SALARY or value > Employee.MAX_SALARY:
            raise ValueError(
                f"Salary must be between {Employee.MIN_SALARY} "
                f"and {Employee.MAX_SALARY}, got {value}"
            )
        self._salary = value

    # Applies the given percentage hike after validating the hike percentage
    def apply_hike(self, percent):
        if percent < 0 or percent > 50:
            raise ValueError("Hike percentage must be between 0 and 50")

        new_salary = self.salary + (self.salary * percent / 100)
        self.salary = new_salary

        return self.salary

    # Calculates and returns the employee's PF contribution
    def calculate_pf(self):
        return self.salary * Employee.pf_percentage / 100

    # Changes the employee's department and returns a message describing the transfer
    def transfer_department(self, new_dept):
        old_dept = self._department
        self._department = new_dept

        return f"{self.name} moved from {old_dept} to {new_dept}"

    # Class method: returns the total number of Employee objects created
    @classmethod
    def get_total_employees(cls):
        return cls.total_employees

    # Static method: checks whether a salary is a valid number within the allowed range
    @staticmethod
    def is_valid_salary(amount):
        if not isinstance(amount, (int, float)):
            return False

        return Employee.MIN_SALARY <= amount <= Employee.MAX_SALARY

    # Returns a formatted string representation of the Employee object
    def __str__(self):
        return (
            f"Employee[{self.emp_id}] {self.name} | "
            f"{self._department} | Rs.{self.salary:,.2f}"
        )


# Main function: creates employees and demonstrates all Employee functionalities
def main():
    print(f"Company: {Employee.company_name}")
    print(f"Employees before: {Employee.get_total_employees()}")

    # Create two Employee objects
    e1 = Employee(101, "Ravi Kumar", "Engineering", 60000)
    e2 = Employee(102, "Anita Sharma", "Finance", 75000)
    print(e1)
    print(e2)
    print(f"Employees after: {Employee.get_total_employees()}")
    print(f"PF for e1: {e1.calculate_pf()}")
    print(f"After 10% hike: {e1.apply_hike(10)}")
    print(e1.transfer_department("Data Science"))
    print(f"is_valid_salary(9000): {Employee.is_valid_salary(9000)}")

    try:
        e1.salary = 5000
    except (TypeError, ValueError) as error:
        print(f"Blocked: {error}")

    try:
        e1.emp_id = 999
    except AttributeError as error:
        print(f"Blocked: {error}")
    print(f"protected : {e1._department}")
    print(f"private : {e1._Employee__pan_number}")


if __name__ == "__main__":
    main()
