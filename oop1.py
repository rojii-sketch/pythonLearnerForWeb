#In the case where you want to create  multiple objects with similar properties and behaviors,but different values, we create variables without giving them values.

class Dog :
    def __init__(self, name, breed, age): #the __init__ method is a special method that is called when an object is initialized in order to use the same variable to assign different values.
        self.name = name
        self.breed = breed
        self.age = age
        #creating objects of the dog class
dog1 = Dog("Tito", "German Shepherd", 3)
print(dog1.name, dog1.breed, dog1.age)


dog2 = Dog("Bob", "chiwawa", 2)
print(dog2.name, dog2.breed, dog2.age)

dog3 = Dog("Merry", "Siberian husky", 19)
print(dog3.name, dog3.breed, dog3.age)