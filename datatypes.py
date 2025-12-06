

number = -5 #integer
second =56.78 #float
greeting = "hey hey" #string 
ispythonfun = True #boolean
studentinfo = {

"name": "Rodgers",
"age": 20,
"course": "python programming",
"nationality": "kenyan"


} #dictionary -key:value pairs


#Data structures -Multiple values stored in a single varables
cars = ["Toyota", "Nissan", "Mazda", 345] #list - ordered and changeable (array carry only similar data types unlike a list which can carry different data types, both list and array use the squre brackets to rep them)
fruits = ("banana", "orange", "apple") #tuple - elements are ordered and unchangeable
countries = {"kenya", "germany", "france", "italy"} #set -unordered and unindexed
print(studentinfo)



print(number)
print(second)
print(greeting)
print(ispythonfun)
print(cars)
print(fruits)
print(countries)
print("The student course is", studentinfo["course"])


#typecasting -coverting one data type to another
print(float(number))
print(int(second))

