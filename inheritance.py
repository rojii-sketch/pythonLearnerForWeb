#inheritance is a process of inheriting properties and behaviors from a parent class to a child class
#polimorphism - the ability to take many forms
#the class whose members you are borrowing, is known as the parent class or base class or super class
#the class that borrows the members from the parent class is known as the child class or derived class or sub class
class Animal:
    isMammal = True

    def movement(self):
        print("Animal is moving")



#child class inheriting from the parent class Animal
class Duck(Animal):
    hasFearthers = True
    def swim(self):


        print("Duck is swimming")
    def sound(self):
        print("Quacks!!!")

class cat (Animal):
    def meaow(self):
        print("meow! meow!")




#creating objects
a = Animal()


d = Duck()


c = cat()


