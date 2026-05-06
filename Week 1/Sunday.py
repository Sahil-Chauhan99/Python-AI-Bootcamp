# def greet(name):
#     print(f"Hello! {name}: Welcome to AI Bootcamp!")

# greet("Sahil")
# greet("Kartik")
# greet("Sharad")

# def add_numbers(a, b):
#     result = a+b
#     return result

# answer = add_numbers(10, 5)
# print(f"Answer hai: {answer}")

# def calculate_salary_hike(current, percent):
#     hike = (current * percent) / 100
#     new_salary = current + hike
#     return new_salary

# result = calculate_salary_hike(5, 300)
# # print(f"Target Salary : {result} LPA")
# tax = result * 0.3
# in_hand = result - tax
# print(f"gross : {result} LPA")
# print(f"In-Hand approx : {in_hand} LPA")

# def bmi_calculator(height, weight):
#     BMI = weight/(height*height)
#     return BMI

# result = bmi_calculator(1.75, 76)
# if 0 < result < 18.5:
#     print("Underweight!")
# elif 18.5 <= result <= 24.9:
#     print("Normal")
# elif 25 <= result < 29.9:
#     print("OverWeight")
# else:
#     print("Obese")

# grocery = ["milk", "eggs", "bread", "rice", "dal"]
# print(grocery)
# print(grocery[0])
# print(grocery[-1])
# print(len(grocery))

# grocery = ["milk", "eggs", "bread", "rice", "dal"]
# # grocery.append("sugar")
# # print(grocery)

# # grocery.remove("eggs")
# # print(grocery)

# # grocery[0] = "butter"
# # print(grocery)

# # print("rice" in grocery)
# # print("eggs" in grocery)
# for item in grocery:
#     print(f"Buy: {item}")

# person = {
#     "name" : "Sahil",
#     "age" : 27,
#     "city" : "Gurgaon",
#     "job" : "QA Analyst"
# }
# # print(person["name"])
# # print(person["city"])
# person["city"] = "Dubai"
# print(person["city"])

# person["target_salary"] = 20
# print(person["target_salary"])

# del person["job"]
# print(person)

# print("name" in person)
# print("job" in person)

# coordinates = (28.6, 77.2)
# print(coordinates)
# print(coordinates[0])
# print(coordinates[1])

# coordinates[0] = 30

# profile = {
# #     "Name" : "Sahil Chauhan",
# #     "Skills" : ["Leadership", "Communication", "Python", "Java", "Logic Building", "Problem-Solving", "Exception-Handling"],
# #     "Goals" : ("20 LPA", "Dubai")
# # }
# # for Skills in profile["Skills"]:
# #     print(f"I have : {Skills}")

# # print(f"Target Salary: {profile['Goals'][0]}")
# # print(f"Target City: {profile['Goals'][1]}")