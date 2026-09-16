# Build a Hospital Management System using inheritance:

# Person — name, age, gender, mobile; a method show_details()
# Doctor(Person) — adds specialization, consultation_fee; a method treat(). Its __init__ must call super().__init__()
# Cardiologist(Doctor) — adds perform_surgery(); override treat() and use super().treat() inside it
# Patient(Person) — adds patient_id, disease
# Then:

# Create one of each and call every method
# Print the MRO of Cardiologist
# Use isinstance() to prove a Cardiologist is also a Doctor and a Person
# Show that a Person object cannot call treat(), and explain why in a comment

class Person():
    def __init__(self, name, age, gender, mobile):
        self.name = name
        self.age = age
        self.gender = gender
        self.mobile = mobile

    def show_details(self):
        print("Showing the details of a person: ")
        print(
            f"Name: {self.name}   age: {self.age}   gender: {self.gender}   mobile: {self.mobile}")


class Doctor(Person):
    def __init__(self, name, age, gender, mobile, specialization, consultation_fee):
        super().__init__(name, age, gender, mobile)
        self.specialization = specialization
        self.consultation_fee = consultation_fee

    def treat(self):
        print('Doctor is treating the patient')


class Cardiologist(Doctor):
    def treat(self):
        super().treat()
        print('Cardilogist is treating the patient')

    def perform_surgery(self):
        print('Cardiologist is performing the surgery')


class Patient(Person):
    def __init__(self, name, age, gender, mobile, patient_id, disease):
        super().__init__(name, age, gender, mobile)
        self.patient_id = patient_id
        self.disease = disease


person = Person("Varun", 20, 'Male', 9912477197)
person.show_details()
d = Doctor('Aravind', 35, 'Male', 7894561354, 'Neuro', 5000)
d.treat()
c = Cardiologist('Subbu', 40, 'Male', 7525854852, 'Cardio', 6000)
print(isinstance(c, Doctor))
print(isinstance(c, Person))
c.treat()
c.perform_surgery()
p = Patient("Rahul", 30, "Male", 9876543210, 101, 'Fever')
p.show_details()
print(Cardiologist.__mro__)
# person.treat()  # Person does not have a treat() method.
# Python searches Person and then its parent object class, but treat() is not found,
# so it raises AttributeError.
