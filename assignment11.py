    
#---studentInfo---#

class Student:
    college_name = "KHCG"

    def __init__(self, name):
        self.name = name

    def show(self):
        print(f"Name:{self.name}, College:{Student.college_name}")

s1 = Student("Aditi")                
s2 = Student("Ayush")                
s3 = Student("Mayank")                
s4 = Student("Anshuman")                
s5 = Student("Dhruvi")                

for s in [s1, s2, s3, s4, s5]:
    s.show()