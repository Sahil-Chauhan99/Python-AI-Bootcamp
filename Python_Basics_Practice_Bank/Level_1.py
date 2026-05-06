import math
# Question 1

# name = input("What is your Name?\n")
# age = int(input("What is your Age?\n"))

# print(f"Hello {name}, you are {age} years old.")

# Question 2

# num1 = int(input("Please enter first Number:\n"))
# num2 = int(input("Please enter second Number:\n"))

# total = num1 + num2
# difference = num1 - num2
# product = num1 * num2
# division = num1 / num2

# print(f"Sum of the entered two numbers is: {total}")
# print(f"Difference of the entered two numbers is: {difference}")
# print(f"Product of the entered two numbers is: {product}")
# print(f"Division of the entered two numbers is: {division}")

# Question 3

# tapman = float(input("Please enter temperature in Celsius:\n"))

# Fahrenheit = (tapman * 9/5) + 32
# print(f"Temperature in F will be {Fahrenheit}.")

# Question 4

# num1 = int(input("Please Enter a Number:\n"))

# if num1%2==0:
#     print(f"{num1} is Even!")
# else:
#     print(f"{num1} is Odd!")

# Question 5

# n1 = int(input("Enter First Number:\n"))
# n2 = int(input("Enter Second Number:\n"))
# n3 = int(input("Enter Third Number:\n"))

# if n1>=n2 and n1>=n3:
#     print(f"{n1} is the biggest number")
# elif n2>=n1 and n2>=n3:
#     print(f"{n2} is the biggest number")
# else:
#     print(f"{n3} is the biggest number")

# Question 6

# rad = float(input("Enter the radius of the circle:\n"))

# circum = 2 * math.pi * rad
# area = math.pi * rad * rad

# print(f"Circumference of the given Circle is: {circum}")
# print(f"Area of the given Circle is: {area}")

# Question 7

# num1 = int(input("Please enter a Number:\n"))

# if num1>0:
#     print(f"{num1} is a positive Number.")
# elif num1<0:
#     print(f"{num1} is a negative Number.")
# else:
#     print(f"{num1} is ZERO.")

# Question 8

# num1 = int(input("Enter the first Number:\n"))
# num2 = int(input("Enter the second Number:\n"))
# print(f"Number before Swap {num1}, {num2}")

# num1, num2 = num2, num1
# print(f"Swapped values are {num1}, {num2}")

#  Question 9

# total = int(input("Please enter the total number of seconds that requires conversion:\n"))

# hours = total // 3600
# remaining = total % 3600

# minutes = remaining // 60
# seconds = remaining % 60

# print(f" {hours} hour(s) : {minutes} minute(s) : {seconds} second(s)")

# Question 10

# num = int(input("Please Enter the 5 Digit number:\n"))
# total = 0

# while num>0:
#     remainder = num % 10
#     total = total + remainder
#     num = num // 10

# print(f"Sum of digits: {total}")
