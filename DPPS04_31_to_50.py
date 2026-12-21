import random
integers_100_to_1000 = list(range(-1001,1001))
random.shuffle(integers_100_to_1000)
#print(integers_100_to_1000[-1])
max_int = 0
min_int = 100000
for i in integers_100_to_1000:
    if i > max_int:
        max_int = i
    if i < min_int:
        min_int = i
print(f"Maximum Integer = {max_int}")
print(f"Minimum integer = {min_int}")
snd_max = 0
for i in integers_100_to_1000:
    if snd_max < i < max_int:
        snd_max = i
print(f"2nd largest integer = {snd_max}")
max_even = integers_100_to_1000[0]
for i in integers_100_to_1000:
    if i % 2 == 0 and i > max_even:
        max_even = i
print(f"Greatest even = {max_even}")
min_odd = integers_100_to_1000[0]
for i in integers_100_to_1000:
    if i % 2 == 1 and i < min_odd:
        min_odd = i
print(f"Minimum odd number = {min_odd}")
numbers = [14, -8, 42, 7, -8, 23, 14, 0, 42, -15, 7, 23, 14, -8, 35, 0, -15, 42, 7, 23, -8, 14, 35, -15, 0, 42, 7, 35, 23, -3]
target = -15
count = 0
for i in numbers:
    if i == target:
        count += 1
print(f"{target} has repeated {count} times.")
# user_input = int(input("Enter a number: "))
# found = False
# for i in numbers:
#     if user_input == i:
#         found = True
# print(f"{user_input} exits in the list: {found}")
'''Qn 38 Sol'''
total = sum(numbers)
average = total / len(numbers)
count = 0
for i in numbers:
    if i > average:
        count += 1
print(f"average = {average}\n"
      f"No of numbers greater than average = {count}")
'''QN 39 Sol'''
max_num = numbers[0]
min_num = numbers[0]
for i in numbers:
    if i > max_num:
        max_num = i
for i in numbers:
    if i < min_num:
        min_num = i
print(f"maximum number = {max_num}\n"
      f"minimum number = {min_num}\n"
      f"Difference b/w maximum and minimum = {max_num - min_num}")
#'''QN 41 Sol'''
for i in range(1,101):
    print(i)
#'''QN 42 Sol'''
for i in range(100, 0, -1):
    print(i)
#'''QN 43 Sol'''
for i in range(5, 101, 5):
    print(i)
#'''QN 44 Sol'''
for i in range(100, 0, -10):
    print(i)
#'''QN 45 Sol'''
total = 0
for i in range(1, 101):
    total += i
print(f"Sum of 1st 100 natural numbers = {total}")
#'''QN 46, 47 Sol'''
even_sum = 0
odd_sum = 0
for i in range(1, 101):
    if i % 2 == 0:
        even_sum += i
    if i % 2 == 1:
        odd_sum += i
print(f"Sum of Even number from 1 to 100 = {even_sum}")
print(f"Sum of Odd number from 1 to 100 = {odd_sum}")
#/////QN 48 & 49 Sol\\\\
sq_sum = 0
cub_sum = 0
for i in range(1, 20):
    sq_sum += i**2
    cub_sum += i**3
print(f"Sum of Square of numbers from 1 to 20 = {sq_sum}\n"
      f"Sum of Cub of numbers from 1 to 20 = {cub_sum}")
#/////QN 50 Sol\\\\
user_input = int(input("Enter your choice for 'n' to add the sequence: "))
sum_to_n = 0
for i in range(1, user_input + 1):
    sum_to_n += i
print(f"Sum to {user_input} terms = {sum_to_n}")






