# def check_status(status_code):
#     if status_code == 200:
#         return "OK"
#     else:
#         return "Error"

# print(check_status(200))
# print( check_status(404))

# def calculate_bonus(salary, bonus_percent =10):
#     if salary > 0:
#         return salary + (salary* bonus_percent/100)
#     else:
#         return "no salary"

# print(calculate_bonus(50000))
# print( calculate_bonus(50000,20))

# def multiply_all(*numbers):
#     total = 1
#     for n in numbers:
#         total = total*n
#     return total
# print(multiply_all(2,3,4))

# def show_type(*details):
#     print(type(details))

# show_type(a=1, b=2)

# def build_ticket(**fields):
#     return fields

# print(build_ticket(ticket_id= "ID-45236", status = "open", priority = 'High'))

# def process_order(order_id, *items, discount=0, **customer_info):
#     print("Order:", order_id)
#     print("Items:", items)
#     print("Discount:", discount)
#     print("Customer info:", customer_info)

# process_order("ORD-1", "shoes", "socks", discount=10, city="Delhi", vip=True)


# def handle_request(endpoint, *filters, timeout= 30, **headers):
#     return {
#         "endpoint" : endpoint,
#         "filters": filters,
#         "timeout": timeout,
#         "headers": headers

#     }
# print(handle_request("/users", "active", "verified", timeout=60, auth = 'Beare xyz', client = "mobile"))

# def square(x):
#     return x **2
# square_lambda = lambda x: x**2

# print(square(6))
# print(square_lambda(6))

# classify = lambda code: "succes" if code < 400 else "Failure"
# print(classify(250))
# print(classify(500))
# print(classify(400))

# transactions = [200, 1500, 50, 3000, 800]
# transactions.sort(key=lambda x : 0 if x< 1000 else 1)
# print(transactions)
# nums = [1,2,3,4,5]
# # squared = []
# # for i in nums:
# #     squared.append(i**2)
# # print(squared)
# squared = map(lambda n: n**2, nums)
# print(squared)

# def to_upper(s):
#     return s.upper()

# names = ["vansh", "raj", "priya"]
# # print(to_upper(names))
# print(list(map(to_upper, names)))

# prices = [200, 450, 1200, 80, 999]
# gst_included = map(lambda n: round(n*1.18, 3), prices)
# print(list(gst_included))

# salaries = [25000, 60000, 45000, 90000, 15000]
# taxes = map(lambda s : round(.2*s if s>50000 else .1*s, 2), salaries)
# print(list(taxes))

# transactions = [200, 1500, 50, 3000, 800, 45, 2200]
# greator_than_1000= filter(lambda t: t>1000, transactions)
# print(list(greator_than_1000))


from modules_and_packages import add
print(add(5,3))