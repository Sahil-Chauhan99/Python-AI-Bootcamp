def grade_calculator():
    try:
        marks = int(input("Enter Marks Scored: "))
    except ValueError:
        print("Invalid Marks!")
        return
    with open("results.txt", "a") as file:
        if marks < 0 or marks > 100:
            print("Invalid Marks!")
        elif marks >= 90:
            file.write(f"Student Marks: {marks}\n")
            file.write(f"Grade: A Grade\n")
        elif 75 <= marks < 90:
            file.write(f"Student Marks: {marks}\n")
            file.write(f"Grade: B Grade\n")
        elif 60 <= marks < 75:
            file.write(f"Student Marks: {marks}\n")
            file.write(f"Grade: C Grade\n")
        elif 40 <= marks < 60:
            file.write(f"Student Marks: {marks}\n")
            file.write(f"Grade: D Grade\n")
        elif marks < 40:
            file.write(f"Student Marks: {marks}\n")
            file.write(f"Grade: Fail\n")
        else:
            file.write(f"Enter Valid Marks\n")
        return
        
grade_calculator()