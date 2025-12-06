age = int(input("Enter age ;"))
if age >= 18:
    print("you are qualified to  be a voter")
else:
    print("You are not qualified to be a voter")
print()
    #a program to check for the largest number among three numbersfirst = 34
first = int(input("Enter first number :"))
second =int(input("Enter second number :"))
third =int(input("Enter third number :"))

if first > second and first > third:
    print(first, "is the largest number")
elif second > first and second > third:
    print(second, "is the largest number")
else:
    print(third, "is the largest number")