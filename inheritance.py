class Parent: 
    def show(self): 
        print("Parent Class")


class Child(Parent): 
    def display(self): 
        print("Child class")

c = Child()
c.display()
c.show()