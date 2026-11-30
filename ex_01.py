class Student:
    def introduce(self):
        print("Hello! My name is",self.name)

s1 = Student()
s1.name = "Samad"
s2 = Student()
s2.name = "Iqra"

s1.introduce()
s2.introduce()