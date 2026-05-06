import random
number = random.randint(1, 100)

with open("Magic.txt", "a") as file:
    for attempt in range (1, 8):
        num = int(input("Please Enter the number of your choice ranging from 1 to 100: "))
        file.write(f"Attempt {attempt} : {num}\n")
        if num<1 or num>100:
            print("Please Enter a number from the range.")
        elif number == num:
            print("7 Crore!!! Ek dum Sahi uttar h aapka.")
            break
        elif number>num:
            print("Chota Number choose kiye h aap.")
        elif number<num:
            print("Badaa Number choose kiye aap.")
    else:
        print(f"Game-Over! Sahi number tha: {number}")