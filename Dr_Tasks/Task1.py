# --------------------------------SET 1------------------------------------------------------------

# 1.1 Cricket Over Analyser

import array as arr

# user_input = input("Enter integers separated by space: ")
# numbers = list(map(int,user_input.split()))

# total_runs = 0
# highest_runs=float('-inf')
# lowest_runs = float('inf')
# average=0
# cnt =0
# n=len(numbers)
# bytes_used = n*4

# for i in range(0,n):
#     total_runs+=numbers[i]
#     highest_runs=max(highest_runs,numbers[i])
#     lowest_runs=min(lowest_runs, numbers[i])
#     if(numbers[i]==0):
#         cnt=cnt+1

# average = total_runs/n
# print("Total runs: ", total_runs)
# print("Highest over: ", highest_runs)
# print("Lowest over: ", lowest_runs)
# print("Average per over: ",average)
# print("Maiden overs: ", cnt)
# print("Bytes used: ", bytes_used)


# --------------------------------------------------------------------------------

# 1.2 Array Surgery

# user_input = input("Enter integers separated by space:")
# numbers = list(map(int,user_input.split()))

# my_array = arr.array('i', numbers)

# my_array.append(60)
# print("After append:",my_array)

# my_array.insert(1,15)
# print("After insert:",my_array)

# my_array.remove(30)
# print("After remove:",my_array)

# my_array.pop(0)
# print("After pop:",my_array)


# print("After reverse: ",my_array[::-1])

# --------------------------------------------------------------------------------------------------

# 1.3 Second Highest Scorer

# user_input = input("Enter integers separated by space: ")
# numbers = list(map(int,user_input.split()))

# maxi1=float('-inf')
# maxi2=float('-inf')

# n= len(numbers)

# for i in range(0,n):
#     if (numbers[i]>maxi1):
#         maxi2=maxi1  
#         maxi1=numbers[i]
#     elif (numbers[i]>maxi2 and numbers[i]!=maxi1):
#         maxi2=numbers[i]

# if(maxi2!=float('-inf')):
#     print("Second largest = ", maxi2)
# else:
#     print("No second largest")

# -----------------------------------------------------------------------------------------------

# 1.4 Left Rotate by k

# user_input = input("Enter integers separated by space: ")
# numbers = list(map(int,user_input.split()))

# k=int(input("Enter nunber of rotations required: "))

# d=0
# while(d < k):
#     temp = numbers[0]
#     numbers.pop(0)
#     numbers.append(temp)
#     d=d+1

# print(numbers)

# ------------------------------------------------------------------------------------------------------

# 1.5 Merge Two Sorted Arrays

# user_input1 = input("Enter integers separated by space for first array:")
# numbers1 = list(map(int,user_input1.split()))

# user_input2 = input("Enter integers separated by space for second array: ")
# numbers2= list(map(int,user_input2.split()))

# total_length = len(numbers1)+len(numbers2)
# answer=[0]*total_length

# i = 0
# j = 0
# k = 0
# while(i < len(numbers1) and j < len(numbers2)):
#     if(numbers1[i]<numbers2[j]):
#         answer[k]=numbers1[i]
#         k=k+1
#         i=i+1
#     elif(numbers1[i]>numbers2[j]):
#         answer[k]=numbers2[j]
#         k=k+1
#         j=j+1
#     else:
#         answer[k]=numbers1[i]
#         k=k+1
#         answer[k]=numbers2[j]
#         i=i+1
#         j=j+1
#         k=k+1

# while(i < len(numbers1)):
#     answer[k]=numbers1[i]
#     k=k+1
#     i=i+1
# while(j < len(numbers2)):
#     answer[k]=numbers2[j]
#     k=k+1
#     j = j+1

# print(answer)

# -----------------------------------------------------------------------------------------------------------

#------------------------------------------------ SET 2-------------------------------------

#2.1 Swiggy Order Bill

# def place_order(customer, *items, **charges):
#     print("Customer: ", customer)
#     print(f"Items ordered {len(items)}: ")
#     for i in range(0,len(items)):
#         print(f"{i+1}.{items[i]}")
#     print("Charges: ")
#     for key,value in charges.items():
#         print(f"{key}:{value}")



# place_order("Ravi","Biryani","Coke","Gulab jam",delivery=40,gst=25,discount=50)


# -------------------------------------------------------------------------------------------------------

#2.2 Flexible Calculator

# a=int(input("Enter a: "))
# b=int(input("Enter b: "))

# choice = input("Enter the operator: ")
# if(b==0 and choice=='/'):
#     print("Error : cannot divide by zero")
# else:
#     match choice:
#         case '+':
#             print(a+b)
#         case '-':
#             print(a-b)
#         case '*':
#             print(a*b)
#         case '/':
#             print(a/b)
#         case _:
#             print(f"Error: unknow operator {choice}")

# -------------------------------------------------------------------------------------------------

#2.3 URL Query Builder


# def build_query(**filters):
#     a=""
#     for key,value in filters.items():
#         a += f"{key}={value}&"
#     if(a!=""):
#         print(a)
#     else:
#         print("empty string")

# d={}
# n=int(input())
# for i in range(n):
#     key = input("Enter key: ")
#     value = input("Enter value: ")
#     d[key]=value

# build_query(**d)

# -------------------------------------------------------------------------------------

#2.4 The Shopping Cart Bug

# def add_to_cart(item):
#     cart=[]
#     cart.append(item)
#     return cart


# print(add_to_cart("pen"))
# print(add_to_cart("book"))
# print(add_to_cart("bag"))

# we have to declare array inside the function

# ------------------------------------------------------------------------------------------------

# 2.5 Student Report Card

# def report(name,m,section,year):
#     print("Student: ", name)
#     print("Section: ", section)
#     print("Year: ",year)
#     print("Marks: ",m)
#     total_marks=0
#     for i in range(0,len(m)):
#         total_marks+=m[i]
#     print("Total: ",total_marks)
#     print("Average: ",total_marks/len(m))
#     if(total_marks/len(m) >= 40):
#         print("PASS")
#     else:
#         print("FAIL")

# name = input("Enter a name: ")
# marks= input("Enter marks: ")
# m = list(map(int, marks.split()))
# section = input("Enter a section: ")
# year = int(input("Enter year: "))

# report(name,m,section,year)


# ---------------------------------------------------------------------------------------------

# 2.6 Predict, Then Run

# commet : 
# 1,[1],(),{}
# 2,[9,2],(),{}
# 3,[1,3],(),{}
# 4,[7,4],(8,9),{'x':10}

# def mystery(a, b=[], *c, **d):
#     b.append(a)
#     return a, b, c, d

# print(mystery(1))
# print(mystery(2, [9]))
# print(mystery(3))
# print(mystery(4, [7], 8, 9, x=10))


# -------------------------------------------------------------------------------------------------

# ---------------------------------------------------SET 3 -Global vs Local Variables-------------------------------------

# 3.1 Scope Puzzle Pack

# Puzzle A
# comment:
# 10
# 20

# Puzzle B
# comment:
# 5

# Puzzle C
# comment :
# enclosing

# Puzzle D
# comment:
# 99


# x = 10
# def f():
#     global x
#     print(x)
#     x = 20
# f()
# print(x)

# x = 5
# def f(x):
#     x = 10
# f(x)
# print(x)

# x = "global"
# def outer():
#     x = "enclosing"
#     def inner():
#         print(x)
#     inner()
# outer()





# ---------------------------------------------------------------------------------------------------------


# 3.2 Movie Ticket Counter

# Total_seats = int(input("Enter total number of seats: "))
# Available_seats = Total_seats
# def book(n):
#     global Total_seats

    
#     if(n<=Total_seats):
#         Total_seats = Total_seats - n
#         print(f"Booked {n} seats.Remaining: {Total_seats}")
#     else:
#         print(f"Only {Total_seats} seats left.Booking failed")

# def cancel(n):
#     global Total_seats
#     Total_seats = Total_seats + n
#     print(f"Cancelled {n} seats. Remaining: {Total_seats}")

# def status():
#     print(f"{Total_seats} seats available out of {Available_seats}")

# book(3)
# book(10)
# book(200)
# cancel(5)
# status()

# ------------------------------------------------------------------------------------------

# 3.3 Same Counter, Two Ways
# version A
# count = 0
# def outer():
#     global count
#     count += 1
#     return count
# c=outer
# print(c())
# print(c())
# print(c())

# version B

# def outer():
#     count = 0
#     def inner():
#         nonlocal count
#         count += 1
#         return count
#     return inner

# c=outer()
# print(c())
# print(c())
# print(c())

# ------------------------------------------------------------------------------------------

# 3.4 LEGB in One File

# L-Local variable
# E-Enclosing variable
# G-Global variable
# B-Built-in

# First we have to see the local variable,if it is not present we have to see the enclosing variable when there is a nested function
# then we have to see the global varibale and at last the built-in functions

# -----------------------------------------------------------------------------------------------------

# ----------------------------------------------------SET 4 - Factorial(Iterative)--------------------------------------------

# 4.1 Factorial Table

# def factorial(i):
    
#         if(i==0 or i==1):
#             return 1
#         else:
#             return i*factorial(i-1)

# n = int(input("Enter a number: "))
# for i in range(n+1):
#     print(f"{i}:{factorial(i):,}")

# ---------------------------------------------------------------------------------------------

# 4.2 Trailing Zeros




# -------------------------------------------------SET 5------------------------------------------

# 5.1 Digit Sum

# def digit_sum(n):
#     if n==0:
#         return 0
#     return (n%10)+digit_sum(n//10)
# user_input = int(input("Enter an integer: "))
# res = digit_sum(user_input)
# print(res)

# ----------------------------------------------------------------------------------------------------

# 5.2 Reverse a String
# def Reverse(s):
#     if(s==""):
#         return ""
#     else:
#         return s[-1]+Reverse(s[:-1])

# user_input = input("Enter a word: ")
# print(Reverse(user_input))


# ------------------------------------------------------------------------------------------------------

# Palindrome Checker

# def check_palindrome(s,i,j):
#     if i >= j:
#         return True
    
#     if s[i].casefold() != s[j].casefold():
#         return False
    
#     return check_palindrome(s,i+1,j-1)

# user_input = input("Enter a word: ")

# if check_palindrome(user_input,0,len(user_input)-1):
#     print("True")
# else:
#     print("False")

# ------------------------------------------------------------------------------------------------

# -------------------------------------------SET 6-Factorial using Recursion--------------------------------

# 6.1 The Classic


# def factorial(i):
    
#         if(i==0 or i==1):
#             return 1
#         else:
#             return i*factorial(i-1)

# n = int(input("Enter a number: "))

# print(factorial(n))

# ---------------------------------------------------------------------------

# 6.2 Visual Trace Printer

# def factorial(4):
#     if(4==0 or 4==1):
#         return 1
#     else:
#         return 4*factorial(3)#<---------------| return 4*6=24 to factorial(4) where called
#                                              #|
# def factorial(3):                            #|
#     if(3==0 or 3==1):                        #|
#         return 1                             #|
#     else:                                    #|
#         return 3*factorial(2)#<---------------| return 3*2=6 to factorial(3) where called
#                                              #|
# def factorial(2):                            #|
#     if(2==0 or 2==1):                        #|
#         return 1                             #|
#     else:                                    #|
#         return 2*factorial(1)      #<---------| return 2*1=2 to factorial(2) where called
#                                              #|
# def factorial(1):                            #|
#     if(1==0 or 1==1):                        #|
#         return 1    #return 1 to factorial(1) where called 

# n=int(input("Enter number:"))
# res = factorial(n)#n=4
# print(res)

# -------------------------------------------------------------------------------------------------
    
# 6.3 The Negative Trap

# comment:
# for the formula factorial(i-1) takes -5 to -6,-7,-8,-9,....-♾️ .It never reaches 0 or 1 so it shows maximum recursion depth exceeded


# def factorial(i):
#         if(i<0):
#             return "ValueError: Factorial is not defined for negative numbers"
#         if(i==0 or i==1):
#             return 1
#         else:
#             return i*factorial(i-1)

# n = int(input("Enter a number: "))

# print(factorial(n))

# -------------------------------------------------------------------------------------------------------------

# 6.4 Recursive Power

# def fast_power(b,e):
#     if(e==0):
#         return 1
#     if(e==1):
#         return b
#     else:
#         return b*fast_power(b,e-1)

# user_base=int(input("Enter the base: "))
# user_exponent=int(input("Enter the exponent: "))

# res = fast_power(user_base,user_exponent)
# print(res)

# ------------------------------------------------------------------------------------------

# 6.5 Double Factorial

# def double_factorial(n):
#     if(n==0 or n==1):
#         return 1
#     else:
#         return n*double_factorial(n-2)

# user_input=int(input("Enter a number: "))
# res = double_factorial(user_input)
# print(res)

# --------------------------------------------------------------------------------------------

# ---------------------------------------------SET7-Higher Order Functions------------------------------------------

# 7.1 Apply Twice

# def apply_twice(func,val):
#     return func(func(val))

# func = lambda x:x+3
# print(apply_twice(func,10))


# def apply_twice(func,val):
#     return func(func(val))

# func=lambda x:x*2
# print(apply_twice(func,5))

# def apply_twice(func,s):
#     return func(func(s))

# func=lambda x: x.upper()
# print(apply_twice(func,"hi"))

# -----------------------------------------------------------------------------------------

#7.2 Function Composer

# def compose(f,g):
#     return lambda x:f(g(x))

# add_one    = lambda x: x + 1
# double     = lambda x: x * 2

# f = compose(add_one, double)    # add_one(double(x))
# print(f(5))                     # 11

# g = compose(double, add_one)    # double(add_one(x))
# print(g(5))                     # 12

# ----------------------------------------------------------------------------------------------------

# 7.3 Menu Dispatch Table


# def add(a,b):
#     print(a+b)
# def sub(a,b):
#     print(a-b)
# def pro(a,b):
#     print(a*b)
# def div(a,b):
#     print(a/b)

# d={
#     "+":add,
#     "-":sub,
#     "*":pro,
#     "/":div,
# }


# num1=int(input("Enter first number: "))
# num2=int(input("Enter second number: "))
# op = input("Enter the operator: ")

# if op in d:
#     d[op](num1,num2)
# else:
#     print(f"Unknow operator: {op}")

# ----------------------------------------------------------------------------------------

# 7.4 IPL Player Sorter

players = [
    {"name": "Kohli",   "runs": 741, "team": "RCB"},
    {"name": "Gill",    "runs": 890, "team": "GT"},
    {"name": "Rahul",   "runs": 616, "team": "LSG"},
    {"name": "Jaiswal", "runs": 625, "team": "RR"},
    {"name": "Samson",  "runs": 616, "team": "RR"},
]

print("By runs (high to low):")
res1 = sorted(players, key = lambda item : item["runs"],reverse=
True)
for i in range (0,len(players)):
    print(f"{res1[i]["name"]}  {res1[i]["runs"]}")
    

print("By team, then runs(high to low):")
res2= sorted(players, key = lambda item : (item['team'], -item['runs']))

for i in range(0,len(players)):
    print(f"{res2[i]['team']}  {res2[i]['name']}  {res2[i]['runs']}")

res3=sorted(players , key = lambda item : len(item['name']))
for i in range (0,len(players)):
    print(f"{res3[i]["name"]}")









    









