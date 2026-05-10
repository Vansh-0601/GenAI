# List — mutable (can change)
# fruits = ["apple", "banana", "mango"]
# fruits[0] = "kiwi"   # works ✓

# # Tuple — immutable (cannot change)
# fruits = ("apple", "banana", "mango")
# fruits[0] = "kiwi"   # TypeError! ✗

# city = ("Aligarh", "Delhi", "Noida", "Gurgoan", "London")
# # print(f"First city : {city[0]} and Last city: {city[4]} ")
# # city[1] = "Beijing"
# v = 1,2,3
# print(type(city))
# print(type(v))
# a= 1,
# b= (1,)
# c= 1
# d= (1)
# print(type(a))
# print(type(b))
# print(type(c))
# print(type(d))

# t = (1, 2, 3, 2, 4,2,2,2,2, 2,3,5,3 ,5)
# print(t.count(3))
# print(t.index(3))
# print(len(t))

# t = ("Vansh", "Raj", "Priya")
# for i in t:
#     print(i)
# print(2 in t)
# print(3 in t)
# print(8 in t)

# t1 = (1,2,3,3)
# t2= (2,3,34,4)
# t= t1 + t2
# # print(t)
# print(t1 * 3)

# name, company, designation = ("vansh", "Wastelink", "QA")
# print(name.title())
# print(company)
# print(designation)

# def employee_detail():
#     return("vansh", "wastelink", "QA")

# name, company, designation = employee_detail()
# print(company)

# a = (1,1,2,3,2,1,4,2)
# print(f"Number of times 1 appear, {a.count(1)}")
# print(f"Number of times 2 appear, {a.count(2)}")

# name, role, salary = ("Vansh", "Developer", 50000)
# print(name)
# print(role)
# print(salary)

# def employee_details():
#     return(("Vansh", "Developer", 50000))

# name, role, salary = employee_details()
# print(name)
# print(role)
# print(salary)


# check = ("Java", "Python", "JavaScript")
# print("Python" in check)

# students = (
#     ("Vansh", 25, "Developer"),
#     ("Raj", 22, "Designer"),
#     ("Priya", 24, "Manager")
# )

# for student in students:
#     print(f"Name: {student[0]}, Age: {student[1]}, Role: {student[2]}")

# students = (
#     ("hema", 27, 50000),
#     ("suresh", 30, 68000),
#     ("Vansh", 32, 120000)
# )
# for student in students:
#     print(f"name: {student[0]}, Age: {student[1]}, salary: {student[2]}")

# locations = (
#     ("Delhi", 28.6139, 77.2090),
#     ("Mumbai", 19.0760, 72.8777),
#     ("Bangalore", 12.9716, 77.5946)
# )
# for city in locations:
#     print(f"city: {city[0]}, latitude: {city[1]}, longitude: {city[2]}")


# employee = (("Vansh", 25), ("Developer", 50000))
# (name,age), (role, salary) = employee
# print(salary)
# products = (
#     ("rice", 100, 2),
#     ("Dal", 180, 1),
#     ("milk", 210, 3)
# )

# total = 0
# for i in products:
#     value = i[1]* i[2]
#     total += value
#     print(f"product name: {i[0]}, product price: {i[1]}, product total quantity : {i[2]}")
#     # print(f"total value of products: {i[1]* i[2]} ")

# print(f"total value of all the products: {total}")

# my_list = [1, 2, 3]
# my_tuple=tuple(my_list)
# print(my_tuple)

# my_list2 = list(my_tuple)
# print(my_list2)
# t = (1,2,3,4)
# l = list(t)
# l.append(5)
# print(l)
# t = tuple(l)
# print(t)

# import time
# start = time.time()
# l = list(range(1000000))
# print("list: ",  time.time() - start)

# start = time.time()
# t = tuple(range(1000000))
# print("tuple: ", time.time() - start)

# import sys
# l = [1,2,3,4,5]
# t = (1,2,3,4,5)
# print(sys.getsizeof(l))
# print(sys.getsizeof(t))

# employee = ("vansh", "sudhir", "rakesh", "sanam", "alam")
# print(employee.index("vansh"))

# coordinates = ((28.6, 77.2), (19.0, 72.8), (12.9, 77.5))
# for i in coordinates:
#     print(f"city lat: {i[0]}, city long {i[1]}")


# skills = ["Python", "SQL", "Excel"]
# skills_tuple = tuple(skills)
# skills_tuple= skills_tuple + ("GenAI",)
# print(skills_tuple)
# skills_list = list(skills_tuple)
# print(skills_list)

# records = (("Vansh",85), ("Raj",32), ("Priya",78), ("Amit",25))
# # # for i in records:
# # #     if i[1]>=40:
# # #         print(f"{i[0]}, congrats you are passed")
# # for name, marks in records:
# #     if marks>= 40:
# #         print(f"{name}, congrats you are passed")
# def students_records(4

# records = (("Vansh",85), ("Raj",32), ("Priya",78), ("Amit",25))
# def student_records(name, marks):
#     return(name, marks)


# name, marks = student_records(("Vansh",85), ("Raj",32), ("Priya",78), ("Amit",25))
# print(f"Name: {name}, Marks: {marks}")
# nums = (1,2,3,4,5,6,7,8,9,10)
# print(sum(i for i in nums if i%2==0))

nums = (3,1,4,1,5,9,2,6)
largest= nums[0]
second = nums[0]
for i in nums:
    if i > largest:
        largest= i
    if i< largest:
        second= i
print(second)