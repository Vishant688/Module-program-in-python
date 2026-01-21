# nums = [10, 20, 30, 40, 50]

# print("First element:", nums[0])
# print("Last element:", nums[-1])
# print("Length of list:", len(nums))

# nums = [10, 20, 30, 40, 50]
# total = sum(nums)
# average = total / len(nums)

# print("Sum =", total)
# print("Average =", average)

# nums = [1, 2, 3, 4]
# nums.reverse()
# print("Reversed list:", nums)

# nums = [40, 10, 30, 20]

# nums.sort()
# print("Ascending:", nums)

# nums.sort(reverse=True)
# print("Descending:", nums)


# nums = [10, 20, 30, 40, 50]

# print("Index of 30:", nums.index(30))


# nums = [5, 10, 15, 20]
# n = 10nums

# if n in nums:
#     print("Number exists in the list")
# else:
#     print("Number does not exist in the list")

# nums = [1, 2, 3, 2, 4, 2]

# print("Count of 2:", nums.count(2))


# nums = [1, 2, 3, 4, 5]

# nums.remove(3)
# print("After remove:", nums)

# nums.pop()
# print("After pop:", nums)


# fruits = ["apple", "banana", "mango"]

# fruits.append("orange")
# fruits.insert(2, "grapes")

# print(fruits)

# colors={"yellow","voilet","black","green","white"}
# print(colors)

# ={2,4,5,5,6,2,1}
# print(nums)


# fruits={"apple","banana","grapes",}
# for item in fruits:
# print(fruits)

# fruits={"apple","banana","grapes","mango"}
# fruits.add("cherry")
# print(fruits)
# fruits.remove("cherry")
# print(fruits)

# fruits.discard("orange")
# print(fruits)

# num={1,2,3,,4,5,6}

# def_hello word():
# print("hello ,word")
# hello word()

# def sum(a,b):
#      print(a+b)
#      sum(6,7)

#    FILE HANDLING EXAMPLE
# file =open("example.txt","w")
# file.write("Hello,python!")
# file.close()

# File.read()=whole line excess 
# file .real(10) = 10 line characters 
# file .readline() = one loine excesss
# file.readlines() = all line excess


# with open(r"C:\Users\visha\OneDrive\Desktop\student.txt","r")as f1:
#    line =f1.read()
#    print(line)
    
#  MODULES
   
   #  Squ=math.sqt(625)
   #  print(sqt)

   # fac=math.factprial(6)
   # print(fact)

   # flor=math.floor(4.7)
   # print(floor)
   # pow=math.power(5,3)
   # print(pow)
# abs=math.fabs(-18)
   # print(abs)

   # radians=math.rad(90)
# print("sin",math.rad)
# print("cos",math.rad)
#  gcd=math.gcd(36,60)
#  print(gcd)
# value=math.exp(3)
# print(value)

# import random
# import string
#    # num=random.randint(1,10)
#    # print("random number:(1 to 10):",num)
#    password =""
#    for i in range(9):
# password += random.choice(string.ascii_letters)
#       print("Generated Password-",password)
#   # print(random.random(0,1))

import datetime
now=datetime.datetime.now()
print("current time & date:",now)

now=datetime.datetime.now()
print("display only the current date:",now)

today=datetime.datetime.today()
print("year:",today.year)
print("month:",today.month)
print("day:", today.day)

now=datetime.datetime.now()
formatted=now.strftime("monday,october 06,2025 09:30:15 AM")
print(formatted)
