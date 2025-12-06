#also called method
#fuction is a block of code which only runs when its called to perform a specific task.
#1.The standard in-built functions
y = max(45, 67, 34, 78)
print("Largest number is", y) #function that already exist

x = min(23, 34, 56, 12, 45)
print("The minimum value is", x)
#2. User-defined funtions -created and defined by the user
def greeting():
    print("Hello world!")


greeting()

#parameters is a variable passed when creating the function and arguments are the values passed to the function during its calling.

def add(num1, num2):
    print("The sum is", num1 + num2)


add(54, 48)

print()


def student(name, age, course, gender):
    print(name, age, course, gender)

student("Rodgers", 29, "programming language", "male")
student("Alice", 24, "data science", "female")











