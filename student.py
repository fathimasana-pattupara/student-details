# Define the Student class
class Student:
    def __init__(self, name, grade, age):  # now includes age
        self.name = name
        self.grade = grade
        self.age = age  # store age

    def display(self):
        print(f"Name: {self.name}, Grade: {self.grade}, Age: {self.age}")  # display age

# Create multiple student objects
student1 = Student("Alice", "A", 14)
student2 = Student("Bob", "B", 15)
student3 = Student("Fatima", "A+", 14)

# Display their details
student1.display()
student2.display()
student3.display()
