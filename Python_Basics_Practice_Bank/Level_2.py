
# Question 11
# marks = int(input("Please enter your marks\n"))

# if marks>=90:
#     print("You Got an A Grade!")
# elif 80<=marks<=89:
#     print("You Got a B Grade!")
# elif 70<=marks<=79:
#     print("You Got a C Grade!")
# elif 60<=marks<=69:
#     print("You Got a D Grade!")
# else:
#     print("You Got a F Grade!")

# Question 12

# print("Please enter a year!\n")
# year = int(input())

# if year % 400 == 0:
#     print("Leap Year!")
# elif year % 100 == 0:
#     print("Not a Leap Year!")
# elif year % 4 == 0:
#     print("Leap Year!")
# else:
#     print("Not a Leap Year")

# Question 13

# print("Please enter the first side of the Triangle: ")
# s1 = int(input())

# print("Please enter the second side of the Triangle: ")
# s2 = int(input())

# print("Please enter the third side of the Triangle: ")
# s3 = int(input())

# if s1+s2>s3 and s2+s3>s1 and s3+s1>s2:
#     print("Triangle can be made easily!")
# else:
#     print("Triangle is not Possible!")

# Question 14

# s1 = int(input("Please enter the first side of the Triangle: \n"))
# s2 = int(input("Please enter the second side of the Triangle: \n"))
# s3 = int(input("Please enter the third side of the Triangle: \n"))

# if s1+s2>s3 and s2+s3>s1 and s1+s3>s2:
#     print("Triangle is easily possible!\n")
#     if s1==s2==s3:
#         print("It will be an Equilateral Triangle. FYI!")
#     elif s1==s2 or s2==s3 or s3==s1:
#         print("It will be an Isoceles Triangle. FYI!")
#     else:
#         print("It will be a Scalene Triangle. FYI!")
# else:
#     print("Sorry! Triangle is not possible with these dimensions!")

# Question 15

# char = input("Enter any character of your choice from A to Z: ").lower()
# if char in "aeiou":
#     print("Yipee! It's a Vowel")
# else:
#     print("It's a Consonant")

# Question 16

# num1 = int(input("Please enter the first number: "))
# num2 = int(input("Please enter the second number: "))
# op = input("Enter Operator (+, -, *, /): ")

# if op == "+":
#     sum = num1+num2
#     print(f"The Sum of the two numbers entered is: {sum}")
# elif op == "-":
#     diff = num1-num2
#     print(f"The difference between the two numbers is: {diff}")
# elif op == "*":
#     prod = num1*num2
#     print(f"The product of the two numbers is: {prod}")
# elif op == "/":
#     if num2==0:
#         print("Division is not Possible.")
#     else:
#         div = num1/num2
#         print(f"The division of the two numbers is: {div}")
# else:
#     print("Please enter correct integer values!")

# Question 17

# unit = int(input("Please enter the Electricity Units consumed this month: "))

# if unit>0 and unit<=100:
#     bill = unit*5
#     print(f"Your bill for the month is: {bill}")
# elif unit>100 and unit<200:
#     fst = 100*5
#     left = unit-100
#     sec = left*8
#     bill = fst+sec
#     print(f"Your bill for the month is: {bill}")
# elif unit>=200:
#     fst = 100*5
#     sec = 100*8
#     left = unit-200
#     thd = left*10
#     bill = fst+sec+thd
#     print(f"Your bill for the month is: {bill}")
# else:
#     print("Please enter the correct values for the Units.")

# Question 18

age = int(input("Please enter the age: "))
