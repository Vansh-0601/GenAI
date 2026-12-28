# import math as m
# # from m import sqrt, pi
# # # number = 9
# # # square_root= sqrt(number)
# # # print(square_root)
# # other_number = 3
# # pi_other_number =pi(float(other_number))
# # print(float(pi_other_number))
# print(m.sqrt(16))
# print(m.pi*2)
# print(m.floor(7.8))
# print("This file's __name__ is:", __name__)
# import math as m


# def add(a, b):
#     return a + b

# if __name__ == "__main__":
#     print("This file's __name__ is:", __name__)
#     number = 9
#     square_root= m.sqrt(number)
#     radius= 3
#     circumference_of_circle= m.pi*radius*2
#     print(square_root)
#     print(circumference_of_circle)

# import json

# response_data= {"status": 200, "user": "vansh", "active": True}


# response =json.dumps(response_data)
# print(type(response))
# print(response)

# new_response= json.loads(response)
# print(type(new_response))
# print(new_response)
# print(json.loads('{"status": 200}'))
# print(json.loads("{'status': 200}"))
# plain_dict = {"active": True}
# print(plain_dict)

# import datetime
# now = datetime.datetime.now()
# print(now)

# print(type(now))
# # print(now.year)
# # print(now.month)
# # print(now.day)
# # print(now.minute)

# date= now.strftime("%Y-%m-%d %H:%M:%S")
# print(date)
# print(type(date))

# now= datetime.datetime.now()
# expires = now + datetime.timedelta(minutes= 30)
# current_time = now + datetime.timedelta(minutes=45)
# current_time2 = now + datetime.timedelta(minutes=15)
# if current_time < expires:
#     print("active")
# else:
#     print("expired")

# if current_time2 < expires:
#     print("active")
# else:
#     print("expired")

# import os

# # print(os.getenv("API_key"))
# # print(os.getenv("API_key", "default-key-123"))
# # print(os.path.exists("modules_and_packages.py"))
# # print(os.path.exists(os.path.join("Python_basics", "modules_and_packages.py")))
# # print(os.path.exists("this_file_does_not_exist.txt"))
# print(os.path.exists(os.path.join("Python_basics", "variables.py")))
# print(os.getcwd())

# print(__file__)
# print(os.path.exists(__file__))

import random

user_id = random.randint(1000, 9999)
roles= ["admin", "editor", "software_developer", "viewer"]
assigned_role= random.choice(roles)
print(user_id)
print(assigned_role)

import random

def flaky_api_call():
    if random.random() < 0.3:
        raise Exception("API timeout")
    return {"status": 200}

for i in range(10):
    try:
        print(flaky_api_call())
    except Exception as e:
        print( "Failed:", e)