class Student:
    school = "ABC School" # class variable
        
    def __init__(self,name):
        self.name = name    # instance variable


s1 = Student("Manohar")
print(s1.name)
print(Student.school)
        