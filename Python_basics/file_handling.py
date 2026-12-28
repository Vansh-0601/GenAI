# f= open("sample2.txt", "a")
# f.write(" Hello, again we go file handling \n")
# f.close()

# f2= open("sample.txt", "r")
# content = f2.read()
# print(content)
# f2.close()

# with open("sample.txt", "w") as f:
#     f.write("Hello, file handling \n")

# with open ("sample.txt", "r") as f2:
#     content= f2.read()
# print(content)

# with open("samplle.txt", "a") as a:
#     a.write("Hello, welcome back\n")

# with open ("samplle.txt", "r") as f2:
#     content= f2.read()
# print(content)


log_lines = [
    "2026-12-27 10:00:01 - status:200 - GET /users\n",
    "2026-12-27 10:00:05 - status:500 - POST /orders\n",
    "2026-12-27 10:00:09 - status:200 - GET /products\n",
    "2026-12-27 10:00:12 - status:404 - GET /invalid\n",
]

with open("api_log.txt", "w") as f:
    f.writelines(log_lines)

with open("api_log.txt", "r") as r:
    content= r.readlines()
    # print(content)
    with open("api_log.txt", "r") as r2:
        for line in r2:
         if "status:500" in line or "status:404" in line:
            print(line)

