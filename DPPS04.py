for i in range(5):
    print("Python")
numbers = [1,2,3,4,5,7,8,9,10]
for number in numbers:
    print(number)
numbers = [10,9,8,7,6,5,4,3,2,1]
for number in numbers:
    print(number)
list = ['Hello1', 'Hello2', 'Hello3', 'Hello4', 'Hello5', 'Hello6', 'Hello7', 'Hello8', 'Hello9', 'Hello10']
for item in list:
    print(item)
for even in range (0, 21,2):
    print(even)
for odd in range (1, 21, 2):
    print(odd)
for number in range(20,41):
    print(number)
for mul_5 in range(5,51,5):
    print(mul_5)
sequence = []
for number in range(1,11):
    sequence.append(number**2)
    print(sequence)
# num = int(input("Enter a number whose table you want: "))
# lenth = num*10
# for num in range(num,lenth +1, num):
#     print(num)
'''Problem No 9'''
for number in range(1,11):
    new_number = number**2
    print(new_number)
'''Problem No 8, Method 2'''
for i in range(1,11):
    mul_5 = i*5
    print(mul_5)
fruits = ["Apple", "Banana", "Mango", "Orange"]
for fruit in fruits:
    print(f"{fruit} is delicious")
numbers = [10, 20, 30, 40, 50]
new_numbers = []
for number in numbers:
    new_numbers.append(number*2)
    print(new_numbers)
numbers.extend(new_numbers)
numbers_50 = []
for i in numbers:
    if i > 50:
        numbers_50.append(i)
        print(numbers_50)
        print(len(numbers_50))
import random
integers = []
even = []
odd = []
for i in range(100):
    integers.append(i)
for i in integers:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)
print(f"Even numbers = {even}\n"
      f"Odd numbers = {odd}")
names = ["Raj", "Amit", "Neha", "Priya", "Kiran", "Rohini", "Sachin", "Ria", "Deepak", "Tina"]
new_names = []
for name in names:
    if len(name) >= 5:
        new_names.append(name)
print(new_names)
even_total = 0
odd_total = 0
for i in even:
    even_total += i
for x in odd:
    odd_total += x
print(f"Sum of all numbers in the list 'even' = {even_total}\n"
      f"Sum of all numbers in the list 'odd' = {odd_total}")
even_sum = 0
odd_sum = 0
for i in range (1,101):
    if i % 2 == 0:
        even_sum += i
for x in range (1,101):
    if x % 2 != 0:
        odd_sum += x
print(f"sum of 1st even numbers b/w 1 & 100 = {even_sum}\n"
      f"sum of all odd numbers b/w & 100 = {odd_sum}")
total = 1
for i in range (1,6):
    total *= i
print(total)
marks =  [78, 85, 92, 66, 81]
total_marks = 0
for mark in marks:
    total_marks += mark
    percent = total_marks / 500 * 100
print(f"Student Total Marks = {total_marks}\n"
      f"and Percentage marks = {percent}%")
mul_3and5_sum = 0
for i in range(1,101):
    if i % 3 == 0 and i % 5 == 0:
        mul_3and5_sum += i
print("Sum of Multiple of 3 b/w 1 & 100 =",mul_3and5_sum)
max = 0
min = 99
integers_more_than_20 = []
for number in integers:
    if number > 20:
        integers_more_than_20.append(number)
random.shuffle(integers_more_than_20)
for i in integers_more_than_20:
    if i > max:
        max = i
    if i < min:
        min = i
print(integers_more_than_20)
print(f"Max number = {max}")
print(f"Min number = {min}")










