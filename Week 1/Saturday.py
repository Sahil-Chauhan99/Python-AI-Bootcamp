# coding: utf-8
# Conditions & Loops

# balance = 1000

# if balance > 500:
#     print("Payment Successful!")
# else:
#     print("Payment Declined!")


# balance = 200

# if balance > 500:
#     print("Payment Successful!")
# else:
#     print("Payment Declined!")

# balance = 300

# if balance >= 1000:
#     print("Premium Customer")
# elif balance >=500:
#     print("Payment Successful")
# elif balance >=100:
#     print("Low Balance Warning!")
# else:
#     print("Insufficient Balance!")

# marks = 9

# if marks >= 90:
#     print("A Grade")
# elif marks >= 70:
#     print("B Grade")
# elif marks >= 50:
#     print("C Grade")
# else:
#     print("Fail! Work Hard next time")

# Loops

# for day in range(0,10,2):
#     print(day)

# for day in range(0,10,2):
#     print(day, end=" ")

# print("Gurgaon" , "Dubai" , sep=" -> ")

# days_remaining = 15

# while days_remaining>0:
#     print(f"doodh deliver ho gya days remaining : {days_remaining}")
#     days_remaining -= 1

# for day in range(1, 16):
#     print(f"Day {day}: Doodh deliver ho gya! ")

# for day in range(1, 16):
#     if day == 5:
#         print("Doodhwaala beemar pad gya! Delivery band.")
#         break
#     print(f"Day {day}: Doodh deliver ho gya!")

# for day in range(1, 16):
#     if day == 5:
#         print("Day 5 chutti thi, delivery nahi hui!")
#         continue
#     print(f"day {day}: doodh deliver ho gaya!")

# for number in range(1, 21):
#     if number % 2 == 0:
#         print(f"Number {number}: even hai")
#     elif number == 15:
#         break
#     elif number % 2 != 0:
#         print(f"Number {number}: odd hai")
#     else:
#         print(f"Number {number}: invalid hai")

# for number in range (1, 21):
#     if number == 15:
#         break
#     elif number % 2 == 0:
#         print(f"Number {number}: even hai")
#     else:
#         print(f"Number {number}: odd hai")

# PRACTICE EXERCISE

# Wrong Attempt
# password = input("Password daalo: ")
# for attempt in range (1, 4):
#     if password == "dubai2027":
#         print("Access granted!")
#         break
#     elif password != "dubai2027":
#         print(f"Galat Password! {attempt} chances remaining", input("Password daalo: "))
#     elif attempt == 1 & password != "dubai2027":
#         print("Account is Locked!")

#Correct Attempt
for attempt in range(1, 4):
    password = input("Password daalo: ")
    if password == "dubai2027":
        print("Access Granted")
        break
    else:
        remaining = 3 - attempt
        if remaining > 0:
            print(f"Galat Password! {remaining} chances remaining")
        else:
            print("Account Locked!")