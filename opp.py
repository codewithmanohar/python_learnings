class Student: 
    def __init__(self, name, marks):
        self.name = name 
        self.marks = marks
       
    
    def display(self): 
        print(self.name, self.marks)

#object 
s1 = Student("Manohar", 90)
s1.display()