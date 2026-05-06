# Calculator

# Ek function banao calculator jo 3 parameters lega:

# num1 → pehla number
# num2 → doosra number
# operation → "add", "subtract", "multiply", "divide"

# Conditions:

# Sahi operation pe sahi result return kare
# "divide" mein agar num2 == 0 toh print karo "Zero se divide nahi kar sakte"
# Galat operation dene pe print karo "Invalid operation"

# operation = "+", "-", "*", "%" 
def calculator():
    num1 = int(input("Pehla Number Daalo: "))
    num2 = int(input("Doosra Number Daalo: "))
    operation = input("Kya operation use krna chahte ho (add, subtract, multiply, divide): ")
    if operation == "add":
        result = num1+num2
        print(f"The sum of the 2 numbers is: {result}")
    elif operation == "subtract":
        result = num1-num2
        print(f"The difference between the two numbers is: {result}")
    elif operation == "multiply":
        result = num1*num2
        print(f"The Multiplication of 2 numbers is: {result}")
    elif operation == "divide":
        if num2 == 0:
            print("Division by 0 cannot happen")
        else:
            result = num1/num2
            print(f"The Division of 2 Numbers is: {result}")
    else:
        print("Enter Valid Operations")

calculator()
