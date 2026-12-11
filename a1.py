def add( a, b ):
    return a + b
def subtraction(a, b):
    return a - b
def multiplication(num1,num2):
    return num1*num2
def division(num1,num2) :
    return num1/num2

num1 = int( input("Enter num1 = "))
num2 = int( input("Enter num2 = "))

print("what you do? ")
print("a. Add")
print("b. Subtraction")
print("c. Multiplicaiton")
print("d. Division")

choice = input("Enter (a, b, c or d) :")

if choice == 'a':
    res = add(num1, num2)
    print(res)
elif choice == 'b':
    res = subtraction(num1, num2)
    print(res)
elif choice == 'c':
    res = multiplication(num1,num2)
    print(res)
elif choice == 'd':
    res = division(num1,num2)
    print(res)


    print()
