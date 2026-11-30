class Student:
    name = ""
    age = 0
    gender = ""

    # Method
    def set_info(self):
        self.name = input("Enter your name: ")
        self.age = int(input("Enter your age: "))
        self.gender = input("Enter Your gender: ")
    def display(self):
        print(f"My name is {self.name}, age is {self.age} and gender is {self.gender}")



s1 = Student()
s1.set_info()
s1.display()

s2 = Student()
s2.set_info()
s2.display()


