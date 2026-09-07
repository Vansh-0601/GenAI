# student = {
#     "name": "sourav",
#     "designation": "developer",
#     "salary": "40lpa",
#     "YOE": "3"
# }
# print(student["designation"])
# print(student["name"])
# print(student["salary"])
# print(student["YOE"])

# student["salary"]= "50lpa"
# student["YOE"]= 4
# print(student["salary"])
# print(student["YOE"])

# del student["YOE"]
# del student["designation"]
# print(student)

# print(student.keys())
# print(student.values())
# print(student.items())

# student = {
#     "name": "Vansh",
#     "designation": " AI developer",
#     "salary": "40lpa",
#     "YOE": "3"
# }

# # print(student["home"])
# print(student.get("home"))
# print(student.get("YOE", "havent purchased"))
# home= student.get("home", "try to purchase after switiching the job")
# print(home)
# student.update({"designation": "AI Developer", "skills": ["Python", "AI"]})
# print(student)

# experience = student.pop("YOE")
# print(experience)
# print(student)
# password = student.pop("password", "there is no password save")
# # print(password)
# experience = student.pop("salary", "no salary")
# # print(experience)
# # print(student)
# # print("salary" in student)
# # print("name" in student)
# # print("YOE" in student)

# for key in student:
#     print(key)
# print()
# for value in student:
#     print(value)

# student = {
#     "name": "Vansh",
#     "designation": "AI developer",
#     "salary": "40lpa",
#     "YOE": "3"
# }
# for key in student:
#     print(key)
# print()
# for value in student.values():
#     print(value)
# print()
# for key,value in student.items():
#     print(f"{key}: {value}")

# response = {
#     "status": "success",
#     "message": "The ticket has been created",
#     "data": "ticket_id:ID-57812"
# }

# print(response.get("status", "NO status"))
# print(response.get("message", "NO message"))
# print(response.get("data", "NO data"))
# print(response.get("error", "NO error found"))

# print()

# profile = {
#     "name": "Vansh Chaturvedi",
#     "current_designation": "QA",
#     "want_to_become": "AI Integration developer",
#     "current_salary": "5.6LPA",
#     "expected_salary": "12lpa",
#     "expected_salary": "18lpa"
# }



# for key,value in profile.items():
#     print(f"{key}: {value}")

# del profile["expected_salary"]
# print(profile)
# empt_dict= dict()
# print(type(empt_dict))
# empt_dict2= {}
# print(type(empt_dict2))
# api_response = {
#     "status": "success",
#     "data": {
#         "user_id": 101,
#         "name": "Vansh",
#         "role": "QA",
#         "expected_role": "AI developer"
#     }
# }

# # print(api_response["data"]["expected_role"])
# print(api_response.get("data", {}).get("expected_role", "not found"))

# response={
#     "status" :"success",
#     "data": {
#         "ticket_id": "ID-54673",
#         "Supplier_id": "12571",
#         "location_id": "8921",
#         "token" : "8721"
#     }
# }

# print(response.get("data", {}).get("token", "not found"))
# token_hide = response["data"].pop("token")
# print(response.get("data", {}).get("token", "not found"))

# users = {
#     "user1": {"name": "Vansh", "role": "QA", "salary": 56000},
#     "user2": {"name": "Raj", "role": "Developer", "salary": 80000},
#     "user3": {"name": "Priya", "role": "AI Engineer", "salary": 120000}
# }

# for user_id, details in users.items():
#     print(f"\n{user_id}:")
#     for key, value in details.items():
#         print(f"{key}: {value}")

# student = {"name": "sourav", "designation": "developer", "salary": "40lpa", "YOE": "3"}
# # print(student["name"])   # direct key access
# student["name"] = "Vansh"
# # # print(student["name"])
# # student["salary"] ="57lpa"
# # del student["YOE"]
# # # print(student)
# # # print(student.keys())
# # # print(student.items())
# # print(student.get("YOE", "deleted"))
# student.update({"designation": "AI developer", "skills": ["python", "AI"]})
# print(student.items())

# nums = [1,2,3,4,5,6,7,8]
# even_number_square= [num**2 for num in nums if num % 2 ==0]
# print(even_number_square)
# What's printed?

# count = 0
# while count < 3:
#     count += 1
#     if count == 2:
#         continue
#     print(count)

# d = {"a": 1, "b": 2} — what's the difference between d["c"] and d.get("c") when "c" doesn't exist?
# Unpack this in one line: record = ("Vansh", 32, "QA") into name, age, role.
# What does for k, v in d.items(): give you on each iteration vs for k in d:?
# responses = [
#     {"endpoint": "/login", "status_code": 200},
#     {"endpoint": "/users", "status_code": 404},
#     {"endpoint": "/orders", "status_code": 500},
#     {"endpoint": "/products", "status_code": 200},
# ]
# # failing_response = {}
# failing_response = {}
# for response in responses:
#     if response["status_code"] >= 400:
#         failing_response[response["endpoint"]] = response["status_code"]
# print(failing_response)


# failing_response = {response : "endpoint" for response in responses if response >= 400}
# print(failing_response)

# dict= {"endpoint": "/login", "status_code": 200}
# # pop = dict.popitem()
# # print(pop)
# dict.clear()
# print(dict)
# student = {"name": "Vansh", "role": "QA"}
# print(student["name"])

# car = {"brand": "Toyota", "model": "Fortuner", "year": 2026}
# # print(car["model"])
# # car["year"] = 2027
# # # car["color"]= "white"
# # car["price"] = 4500000
# # print(car)
# del car["brand"]
# # print (car )
# removed_car = car.pop("model")
# print(removed_car)

# car = {"brand": "Toyota", "model": "Fortuner", "year": 2027, "price": 4500000}
# removed_price = car.pop("price")
# # print(removed_price)
# # print (car)
# # print(car.get("price"))
# # print(car["price"])
# print(car.get("price", "Price has been hide"))

# car = {"brand": "Toyota", "model": "Fortuner", "year": 2027}
# # print(car["color"])
# # print(car.get("color", "Not specified"))
# print("brand" in car)
# print("color" in car)

# car = {"brand": "Toyota", "model": "Fortuner", "year": 2027}
# if "color" in car:
#     print("Car has a color specified")
# else:
#     print("No color info")

# car = {"brand": "Toyota", "model": "Fortuner", "year": 2027}

# for key in car:
#     print(key)
# print()
# for value in car.values():
#     print(value)
# print()
# for key, value in car.items():
#     print(f"{key}: {value}")



# car = {"brand": "Toyota", "model": "Fortuner", "year": 2027, "price": 4500000}
# for key,value in car.items():
#     print(f"{key} -> {value}")

# car = {
#     "brand": "Toyota",
#     "model": "Fortuner",
#     "specs": {
#         "engine": "2.8L Diesel",
#         "seats": 7
#     }
# }
# # print(car["specs"]["seats"])
# print(car.get("spec", {}).get("seats"))

car = {
    "brand": "Toyota",
    "model": "Fortuner",
    "specs": {
        "engine": "2.8L Diesel",
        "seats": 7
    }
}
print(car["specs"]["engine"])
print(car.get("specs", {}).get("mileage", ("not avaialble")))