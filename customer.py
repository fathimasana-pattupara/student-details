class consumer:
    def __init__(self, name, gender, income):
        self.name = name
        self.gender = gender
        self.income = income

    def calculate_income(self, incomeofconsumer):
        self.income = 1 + incomeofconsumer

    def display(self):
        print(f"Name: {self.name}, gender: {self.gender}")
        print(f"income: {self.income}")

# Create objects
consumer1 = consumer("Albin", "male", 50000)
consumer2 = consumer("Anu", "female", 60000)
consumer3 = consumer("jenny", "female", 55000)
consumer4 = consumer("bob", "male", 70000)
consumer5 = consumer("jhon", "male", 65000)

consumer1.display()
consumer2.display()
consumer3.display()
consumer4.display()
consumer5.display()