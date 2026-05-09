# list= []
# print(type(list))
# list= ["ram", "syham", "tezu", "kallo"]
# # print(list)
# print(list[2])
# # for i in list:
# #     print(i[2])
# for i in list:
#     if i == "tezu":
#         print(i)
# list= ["hello", 1,2 ,3, "h00"]
# print(list)
# names= ["ram", "syham", "tezu", "kallo"]
# print(names[-1:-2:-1])

# fruits = ["apple", "banana", "mango", "orange", "grapes", "kiwi"]
# # print(fruits[0:3])
# # print(fruits[4:6])
# # print(fruits[1:5])
# # print(fruits[2:5])

# nums = [10, 20, 30, 40, 50, 60, 70, 80]
# # print(nums[-3:])
# # print(nums[-6:-3])
# print(nums[::-1])

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print(numbers[::2])
# print(numbers[::3])
# print(numbers[::2])
# orders = ["order1", "order2", "order3", "order4", "order5", "order6", "order7", "order8", "order9", "order10"]
# # print(orders[:5])
# # print(orders[-5:])
# # print(orders[::-1])
# # orders[1] = "order11"
# # print(orders)
# orders[2:5] = [20,40,40]
# print(orders)

# rate = [230,450,3450,540,100]
# for i in range(len(rate)):
#     rate[i]= rate[i]* 0.8

# print(rate)

# prices = [200, 600, 800, 1200, 1600, 1900, 2500]
# prices[4:1:-2] = [500, 7]
# print(prices)

# fruits = ["apple", "banana", "mango", "orange", "grapes", "kiwi"]
# fruits[1:]= ["chiku"]
# print(fruits)

# prices = [200, 600, 800, 1200, 1600, 1900, 2500]
# prices.append(500)
# prices.append(3)
# prices.append(4)
# print(prices)
# students = []
# for i in range(5):
#     name = input("enter your name: ")
#     students.append(name)

# print(students)

# tasks= []
# # tasks.append("gym")
# # tasks.append("diet")
# # tasks.append("study")
# # tasks.insert(0,"warm water")
# # tasks.insert(1,"freshen up")
# # tasks.insert(len(tasks), "deep focus")
# # tasks.append(["fruits", "protein"])
# # print(tasks)
# tasks.append("python")
# tasks.insert(0, "python basics first")
# tasks.extend(["Backend APIS", "Django", "FastAPI"])
# print(tasks)

# tasks.extend("GenAI")
# print(tasks)

# cart = ["shoes", "pants", "shoes"]
# # cart.remove("shirt")
# # print(cart)
# # cart.remove("shoes")
# # print(cart)
# # if "shirt" in cart:
# #     cart.remove("shirt")
# # else:
# #     print("shirt not in the list")
# # print(cart)
# # cart.pop(0)
# # print(cart)
# removed= cart.pop(0)
# print(removed)
# print(cart)
# cart.pop()
# print(cart)


# actions = ["typed", "copied", "pasted", "deleted"]
# last = actions.pop(0)
# print(f"undo: {last}")
# print(actions)

# orders = ["order1", "order2", "order3"]
# while orders:
#     current = orders.pop(0)
#     print(f"Processing: {current}")





# cart=  []
# cart.append("pen")
# cart.append("pencil")
# cart.append("shoes")
# cart.append("shocks")
# cart.append("rubber")
# print(cart)


# playlist = ["song1", "song2", "song3", "song4", "song5"]
# playlist.append("song6")
# playlist.insert(0, "intro")
# print(playlist)


# playlist = ["song1", "song2", "song3", "song4", "song5"]
# playlist.remove("song3")
# playlist.pop()
# print(playlist)


# team1 = ["Vansh", "Raj", "Priya"]
# team2 = ["Rohit", "Sneha", "Amit"]
# # team1.extend(team2)
# # team1.insert(2,"kiran")
# # print(team1)
# team = team1 + team2
# print(team)

# while True:
#     grocery= []
#     item = input("enter the items: ")
#     if item== "done":
#         break
#     else:
#         grocery.append(item)
# print(grocery)
# grocery = []
# while True:
#     item = input("enter the item: ")
#     if item == "done":
#         break
#     else:
#         grocery.append(item)
# print(grocery)

# tickets = ["ticket1", "ticket2", "ticket3", "ticket4", "ticket5"]
# while tickets:
#     ticket= tickets.pop(0)
#     print(f"Resolving: {ticket}")

# task_list = []
# while True:
#     task = input("enter the task: ")
#     if task=="add":
#         task_list.append(task)
#     elif task =="remove":
#         task_list.remove(task)
#     elif task=="show":
#         print(task_list)
#     elif task=="exit":
#         break

# task_list = []

# while True:
#     command= input("enter the command (add/remove/show/exit): ")
#     if command == "add":
#         task_name = input("enter the task: ")
#         task_list.append(task_name)

#     elif command== "remove":
#         task_name = input("enter task to remove: ")
#         if task_name in task_list:
#             task_list.remove(task_name)
#         else:
#             print(f"{task_name} not found in the task list")

#     elif command== "show":
#         print(task_list)

#     elif command=="exit":
#         break
        
# playlist = ["song1", "song2", "song2", "song4", "song5"]
# index = playlist.index("song2")
# print(index)
# users = ["Vansh", "Raj", "Priya", "Rohit"]
# user = input("Enter the user name: ")
# if user in users:
#     position= users.index(user)
#     print(f"{user} found at position {position}")
# else:
#     print(f"{user} not found")

# fruits = ["apple", "banana", "mango", "banana"]
# print(fruits.count("apple"))
# print(fruits.count("banana"))
# print(fruits.count("mango"))

# nums = [3, 1, 4, 1, 5, 9, 2]
# # print(nums.sort())
# # nums.sort()
# # print(nums)
# # nums.sort(reverse=True)
# # print(nums)
# # print(sorted(nums))
# # print(nums)
# # print(nums.count(1))
# # nums.reverse()
# # print(nums)
# # nums.sort(reverse=True)
# # print(nums)
# # nums.reverse()
# # print(nums)
# reversed_nums= nums[::-1]
# print(nums)
# print(reversed_nums)
# print(nums)
# nums.reverse()
# print(nums)
# reversed_numss= nums[::-1]
# print(reversed_numss)

# nums = [3, 1, 4, 1, 5, 9, 2]
# nums.clear()
# print(nums)

# cart = ["shoes", "shirt", "pants"]
# # print("order places for:", cart)
# # cart.clear()
# # print("cart is now empty:", cart)
# # cart.remove("pants")
# # print(cart)
# # cart.pop(1)
# # print(cart)
# # item_to_remove= input("enter the item to remove: ")
# # if item_to_remove in cart:
# #     cart.remove(item_to_remove)
# #     print(f"{item_to_remove} removed from the cart")
# # else:
# #     print("Items not in cart")
# cart.pop()
# cart.pop()
# cart.pop()
# print(cart)

# nums = [3, 1, 4, 1, 5, 9, 2, 6]
# largest = nums[0]
# smallest = nums[0]
# for i in nums:
#     if i> largest:
#         largest = i
#     if i< smallest:
#         smallest = i
# print("largest: ", largest)
# print("smallest: ", smallest)

# nums = [1, 2, 3, 2, 4, 1, 5, 3]
# # output → [1, 2, 3, 4, 5]
# new_list= []
# for i in nums:
#     if i in new_list:

#         continue
#     else:   
#         new_list.append(i)
# print(new_list)
# nums = [1, 2, 3, 2, 4, 1, 5, 3]
# # output → [1, 2, 3, 4, 5]
# num_list= []
# for i in nums:
#     num_list.insert(0, i)
# print(num_list)

# nums = [3]
# # output 
# nums= list(set(nums))
# nums.sort(reverse=True)
# if len(nums)>= 2:
#     print("seconf largest:", nums[1])
# else:
#     print("no largest number exist")


        
# nums = [1, 2, 3, 2, 4, 1, 5, 3, 1]
# unique= list(set(nums))

# for i in unique:
#     print(i, ":", nums.count(i))
# list1 = [1, 3, 5, 7]
# list2 = [2, 4, 6, 8]
# # list1.extend(list2)
# # list1.sort()
# # print(list1)
# # merged= []
# # i=j=0

# # while i<len(list1) and j<len(list2):
# #     if list1[i] < list2[j]:
# #         merged.append(list1[i])
# #         i +=1
# #     else:
# #         merged.append(list2[j])
# #         j+= 1

# # merged.extend
# merged= list1 + list2
# print(merged)

# nums = [1, 2, 3, 4, 5]
# n = int(input("enter the value want to shift: "))
# roated= nums[n:] + nums[:n]
# print(roated)
    

# nums = [1, 2, 3, 4, 5, 6]
# target = 7
# output → (1,6), (2,5), (3,4)
# for i in nums:
#     for j in nums:
#         if i + j == target:
#             print("target pair acheived: ", i,j)

# nums = [1, 2, 3, 4, 5, 6]
# target = int(input("enter the targeted value you want: "))
# for i in range (len(nums)):
#     for j in range(i+1, len(nums)):
#         if nums[i] + nums[j] == target:
#             print(f"({nums[i]}, {nums[j]})")

# marks = [45, 32, 78, 55, 20, 90, 41, 38]
# passed_students = 0
# for i in marks:
#     if i >= 40:
#         passed_students += 1
# print(f"total passed students: {passed_students}")

# average_marks = sum(marks)/len(marks)
# print(average_marks)
# highest_marks = marks[0]
# lowest_marks = marks[0]
# for i in marks:
#     if i> highest_marks:
#         highest_marks = i
#     if i< lowest_marks:
#         lowest_marks= i
# print(f"highest marks= {highest_marks}")
# print(f"lowest marks= {lowest_marks}")

# high = max(marks)
# low = min(marks)
# print(high)
# print(low)


# transactions = [500, 1200, 300, 1500, 800, 2000, 150]
# total_amount= sum(transactions)
# print(total_amount)
# largest_transactions= transactions[0]
# for i in transactions:
#     if i> largest_transactions:
#         largest_transactions = i
# print(largest_transactions)
# transactions_above_1000= []
# for i in transactions:
#     if i> 1000:
#         transactions_above_1000.append(i)
# print(transactions_above_1000)

#hello# 
nums = [1, 2, 3, 4, 5]
# doubled= [i*2 for i in nums]
# print(doubled)

# names = ["vansh", "raj", "priya"]
# upper_case = [name.title() for name in names]
# print(upper_case)


# words = ["apple", "banana", "kiwi"]
# length= [len(word) for word in words]
# print(length)

# nums = [1,2,3,4,5]
# cubes = [i**3 for i in nums]
# print(cubes)

# names = ["vansh","raj","priya"]
# first_letter= [i[0] for i in names]
# print(first_letter)

# nums = [1, 2, 3, 4, 5]
# even = [i for i in nums if i % 2 ==0]
# print(even)
# nums = [1,2,3,4,5,6,7,8,9,10]
# greator = [i for i in nums if i>5]
# print(greator)

# names = ["Vansh", "Raj", "Priya", "Amit", "Arjun"]
# start= [i for i in names if i[0]=='A']
# print(start)


# marks = [45, 32, 78, 55, 20, 90, 41, 38]
# passing_marks = [i for i in marks if i >= 40]
# print(passing_marks)

# nums = [1,2,3,4,5,6]
# result = [0 if i%2==0 else i for i in nums]
# print(result)

# marks = [45, 32, 78, 55, 20, 90]
# pass_fail= ["pass" if i>=40 else "fail" for i in marks]
# print(pass_fail)

# prices = [100, 600, 1200, 800, 1800]
# discounted_price = [i*.9 if i>500 else i for i in prices]
# print(discounted_price)

# nested = [[1,2,3], [4,5,6], [7,8,9]]
# # flat= [i for sublist in nested for i in sublist]
# # print(flat)
# even = [i for sublist in nested for i in sublist if i%2==0]
# print(even)

# nums = [1,2,3,4,5,6,7,8,9,10]
# squares = [i**2 for i in nums if i%2==0]
# print(squares)

# words = ["hello", "world", "python", "code", "list"]
# words_len= [i for i in words if len(i)>4]
# print(words_len)

# names = ["vansh", "raj", "priya", "amit"]
# list= [i.title() for i in names]
# print(list)
# nums = [1,2,3,4,5,6,7,8,9,10]
# replace= ["fizz" if i%3==0 else i for i in nums]
# print(replace)


# temperatures = [38, 42, 35, 40, 28, 45]
# weather = ["hot" if i>=40 else "normal" for i in temperatures]
# print(weather)

# salaries = [25000, 45000, 82000, 60000, 15000, 75000]
# tax= [i*.2 if i>50000 else i*.1 for i in salaries]
# print(tax)
# data = [[10,20,30], [40,50,60], [70,80,90]]
# flatten_data = [i for sublist in data for i in sublist]
# print(flatten_data)

# students = [["Vansh",85], ["Raj",32], ["Priya",78], ["Amit",25], ["Rohit",65]]
# passed_students_names = [s[0] for s in students if s[1]>=40]
# print(passed_students_names)
# failed_students = [(s[0], s[1]) for s in students if s[1]<40]
# print(failed_students)

# data = [[1,2,3],[4,5,6],[7,8,9]]
# flat_list = [i for sublist in data for i in sublist if i%3==0]
# print(flat_list)

flat_list = [i*j for i in range(1,6) for j in range(1,6)]
print(flat_list)