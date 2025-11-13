def add(a,b):
    return a + b
def substract(a,b):
    return a - b
def multiply(a,b):
    return a * b
def divide(a,b):
    return a / b

while True:
    print("ARITHMETIC OPERATION")
    print("*****************************")
    print("1. TO PERFORM ADDITION")
    print("2. TO PERFORM SUBSTRACTION")
    print("3. TO PERFORM MULTIPLACATION")
    print("4. TO PERFORM DIVISION")
    print("5. EXIT")
    choice = int(input("Enter your choice:"))
    if choice == 5:
        print("Exiting the program")
        break
    num1 = int(input("Enter first number"))
    num2 = int(input("Enter second number"))

    if choice == 1:
        result = add(num1,num2)
        print("result:", result)

    elif choice == 2:
        result = substract(num1,num2)
        print("result:", result)
         
    elif choice == 3:
        result = multiply(num1,num2)
        print("result:", result)
          
    elif choice == 4:
        result = divide(num1,num2)
        print("result:", result)

    else:
        print("Invalid option, please try again")
          
