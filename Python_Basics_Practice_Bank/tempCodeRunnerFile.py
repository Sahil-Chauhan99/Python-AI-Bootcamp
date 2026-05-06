unit = int(input("Please enter the Electricity Units consumed this month: "))

if unit>0 and unit<=100:
    bill = unit*5
    print(f"Your bill for the month is: {bill}")
elif unit>100 and unit<200:
    fst = 100*5
    left = unit-100
    sec = left*8
    bill = fst+sec
    print(f"Your bill for the month is: {bill}")
elif unit>=200:
    fst = 100*5
    sec = 100*8
    left = unit-200
    thd = left*10
    bill = fst+sec+thd
    print(f"Your bill for the month is: {bill}")
else:
    print("Please enter the correct values for the Units.")