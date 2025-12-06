#oop concepts -involves writing programs using classes and objects
#class -is a blueprint for creating objects
#object -is an instance of a class
#objects have attributes and behaviors
#attributes -are the propereties of an object
class Employee:
    #attributes/characteristics -displayed inform of variables
    def __init__(self, name, gender, position, salary):
        self.name = name
        self.gender = gender
        self.position = position
        self.salary = salary


    #behaviors -displayed in form of methods/functions
    def movement(self):
        print("Employee is walking")
    def work(self):
        print("Employee is working")
#oop enables avoidance of repetition,as you can create multiple objects from a single class
#enables us to write a short code that is easy to maintain and debug
employee1 = Employee() #creating an object of the class Employee
print("Employee 1 is a",employee1.gender)
employee1.movement()




employee2 = Employee()
print("Employee 2 salary sh.",employee2.salary)





employee3 = Employee()
