# for i in range(0,10,4):
#     print(i)

# variable = "vansh chaturvedi"
# for i in variable[::-1]:
#     print(i)

# count= 0
# while count<5:
#     print(count)
#     count= count+1

# count= 9
# while count%2==0:
#     print(count)
#     count= count+1

# attempt = 0
# while attempt<3:
#     pin = input("enter the pin: ")
#     if pin =="":
#         print("PIN cannot be empty")
#         continue
#     if int(pin)==1234:
#         print("access granted")
#         break
#     attempt +=1
#     print(f"wrong pin. {3 - attempt} attempts remaining")
# else:
#     print("card blocked, too many attempts")

# num = 1
# while num<21:
#     if num%7==0:
#         break
#     num +=1
#     print(num)
#     num +=1
# word = input("enter the word: ")
# while word=="quit":
#     continue

# while True:
#     word = input("Enter the word: ")
#     if word=="quit":
#         break
#     print("you entered:", word)
# num =1
# while num<50:
#     if num%15==0:
#         break
#     print(num)
#     num +=1

# num =1
# while num<=10:
#     if num%2!=0:
#         print(num)
#     num +=1
#     # continue

# num = 1
# while num<=10:
#     if num%2==0:
#         num+=1
#         continue
#     print(num)
#     num+=1

# num =1
# while num<=20:
#     if num%3==0:
#         num +=1
#         continue
#     print(num)
#     num+=1

# count = 0
# while count<5:
#     name= input("enter the name: ")
#     if name[0].lower()=="a":
#         continue
#     print(name)
#     count+=1

# num = 1
# while num<=20:
#     if num%7==0:
#         break
#     if num%2==0:
#         num+=1
#         continue
#     print(num)
#     num +=1

# while True:
#     num = int(input("enter the number: "))
#     if num<0:
#         continue
#     if num>100:
#         break
#     print(num)
    
# for i in range(10):
#     if i == 5:
#         break
#     print(i)
# for i in range(3):
#     for j in range(3):
#         print(f"i:{i}, j: {j}")
        

# for i in range(1,4):
#     for j in range(1,4):
#         print(i*j, end = " ")
#     print()

# n= int(input("Enter the value of n: "))
# total = 0
# for i in range(1, n+1):
#     total += i
# print("sum=",total)

# n= int(input("Enter the value of n: "))
# total = 0
# i = 1
# while i<=n:
#     total += i
#     i+= 1
# print("sum=", total)


# n= 0
# while n<100:
#     n/2 != 0
#     n +=1
#     print(n)
# k = int(input("enter the number: "))
# for n in range(2, k+1):
#     is_prime = True

#     for i in range(2, n):
#         if n% i == 0:
#             is_prime = False
#             break
#     if is_prime:
#         print(n)

# order_number = 1
# while order_number<= 50:
#      if order_number% 3 == 0 or order_number%5 ==0:
#           order_number += 1
#           continue
#      print(order_number)
#      order_number += 14

# email = input("pls enter your email: ")

# while True:
#     email= input("Enter your email:")
#     if "@" in email:
#         break
#     else:
#         print("enter the correct email")

# salaries = [25000, 45000, 82000, 60000, 15000, 75000, 90000]
# for i in salaries:
#     if i> 30000 and i< 80000:
#         print(i)

# maths = int(input("enter the marks in subject 1: "))
# english = int(input("enter the marks in subject 2: "))
# science = int(input("enter the marks in subject 3: "))
# hindi = int(input("enter the marks in subject 4: "))
# history = int(input("enter the marks in subject 5: "))
# passed = 0
# if maths >= 40:
#     passed += 1
#     print("Maths: Passed")
# else:
#     print("Maths: failed")
# if english >= 40:
#     passed += 1
#     print("Maths: Passed")
# else:
#     print("Maths: failed")
# if science >= 40:
#     passed += 1
#     print("Science: Passed")
# else:
#     print("Science: failed")
# if hindi >= 40:
#     passed += 1
#     print("Hindi: Passed")
# else:
#     print("Hindi: failed")
# if history >= 40:
#     passed += 1
#     print("History: Passed")
# else:
#     print("History: failed")
# if passed>=3:
#     print(f"congratulations! you passed {passed}/5 subjects - Promoted!")
# else:
#     print(f"You passed only {passed}/5 subjects - Not promoted")

          
# while True:
#     withdrawl_amount= int(input("Enter the withdrawl amount multiple of 500 and greator than 0: "))
#     if withdrawl_amount > 0 and withdrawl_amount%500 == 0:
#         print(f"dispensing: {withdrawl_amount}")
#         break
#     else:
#         print("enter a valid one multiple of 500 and greater than 0")

while True:
    password =  input("Enter your password: ")
    if password.len>=8:
        for char in password:
            if char.isdigit():
                print("Your password is set")
                break
            else:
                print("Need a number in password")

