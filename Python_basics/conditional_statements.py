# age = int(input("what is your age: "))
# if age >=16:
#     print("you are allowed to vote")
# # elif age>18:
# #     print("you are still now allowed to vote")
# # else:
# #     print("you are underage for vote")

# username = "kpish"
# password = "1234"

# if username == "krish" and password == "1234":
#     print("Login successful")
# elif username == "krish" and password != "1234":
#     print("Wrong password")
# # elif username != "krish" and password == "1234":
# #     print("username wrong")
# else:
#     print("User not found")
# has_license = True
# is_drunk = False

# if has_license and not is_drunk:
#     print("You can drive")
# elif not has_license:
#     print("You need a license")
# else:
#     print("You are drunk, cannot drive")

# num= int(input("enter the number: "))
# if num>0:
#     print("the number is positive") 
#     if num%2==0:
#         print("the number is even")
#     else:
#         print("the number is odd")
# elif num==0:
#     print("the number is Zero")
# else:
#     print("the number is negative")

# has_card = True
# pin_correct = True
# Balance = 5000
# amount = int(input("enter the amount:"))
# if has_card:
#     if pin_correct:
#         if Balance>= amount:
#             print("Please collect your cash")
#         else:
#             print("Insufficient fund")
#     else:
#         print("Enter the correct PIN")
# else:
#     print("Please insert card first")

# is_logged_in = False
# item_in_stock = True
# has_address = False

# if not is_logged_in:
#     if item_in_stock:
#         if has_address:
#             print("Order placed!")
#         else:
#             print("Please add delivery address")
#     else:
#         print("Item is out of stock")
# else:
#     print("Please login to continue")

# year = int(input("Enter the year to check whether the year is leap or not: "))
# if year%4==0:
#     if year%100==0:
#         if year%400==0:
#             print("this is a leap year")
#         else:
#             print("this is not a leap year")
#     else:
#         print("this is a leap year")
# else:
#     print("this is not a leap year")


# age= int(input("Enter your age: "))
# have_license= True
# if age>=18:
#    if have_license:
#       print("you can drive")
#    else:
#       print("get license first")
# else:
#    print("too young to drive")   

# cinema= True
# seat_available= True
# if cinema==False:
#     if seat_available:
#         print("ticket booked")
#     else:
#         print("housefull")
# else:
#     print("Cinema is closed today")

# age= int(input("enter the age: "))
# salary = int(input("enter your salary"))
# have_job = True
# if age>= 21:
#     if have_job:
#         if salary>= 30000:
#             print("Loan approved")
#         else:
#             print("salary too low")
#     else:
#         print("need a job to apply")
# else:
#     print("must be 21 or older")

# student_registered= input("are you registered: yes/no: ")
# exam_time = input("is exam_time started: yes or no:")
# student_paid_fees= input("is studnet fees paid: yes/no: ")
# if student_registered=="yes":
#     if exam_time=="yes":
#         if student_paid_fees=="yes":
#             print("you can start the exam")
#         else:
#             print("please pay fees")
#     else:
#         print("Exam hasn't started yet")
# else:
#     print("Please register first")

flight_availablity = input("is flight available or not: yes/no:")
valid_passport= input("are you have valid passport: yes/no")
luggage_weight = int(input("enter the luggage weight: "))
web_check_in= input("is web check-in done: yes/no")
if flight_availablity=="yes":
    if valid_passport=="yes":
        if luggage_weight<=20:
            if web_check_in=="yes":
                print("proceed to boarding gate")
            else:
                print("please complete the web check-in")
        else:
            print("extra luggage charges apply")
    else:
        print("valid passport required")
else:
    print("No flights on this routine")