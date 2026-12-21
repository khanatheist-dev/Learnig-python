import random
#//// QN 51 \\\\
numbers = []
for i in range(10):
    numbers.append(random.randint(1, 100))
print(numbers)
#/// Methode 2 \\\\
numbers = [random.randint(1, 100) for _ in range(10)]
print(numbers)
#//// QN 52 \\\\
for i in range(5):
    i = random.randint(2, 100)
    print(i)
#//// QN 53 \\\\
colours =  ["Red", "Blue", "Green", "Yellow"]
print(random.choice(colours))
#//// QN 54 \\\\
letters =  [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
                   'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
'α', 'β', 'γ', 'δ', 'ε', 'ζ', 'η', 'θ', 'ι', 'κ', 'λ', 'μ',
                 'ν', 'ξ', 'ο', 'π', 'ρ', 'σ', 'τ', 'υ', 'φ', 'χ', 'ψ', 'ω'
]
random_10_letters = [random.choice(letters) for i in range(10)]
print(random_10_letters)
#//// QN 55 \\\\
a_4digit_random_num = random.randint(1000, 10000)
print(a_4digit_random_num)
#//// QN 56 \\\\
random_5_num = [round(random.uniform(-10**10,10**10), 2) for _ in range(5)]
total = 0
for num in random_5_num:
    total += num
print(random_5_num)
print(f"Sum of all random chosen numbers = {round(total, 2)}")
#//// QN 57 \\\\
random_10_num = [random.randint(-10**9, 10**9) for _ in range(10)]
max_num = random_10_num[0]
for i in random_10_num:
    if i > max_num:
        max_num = i
print(random_10_num)
print(f"The maximum integer in 10 randomly chosen numbers = {max_num}")
#//// QN 58 \\\\
count_of_even = 0
for i in random_10_num:
    if i % 2 == 0:
        count_of_even += 1
print(f"The number of even numbers in 10 randomly chosen numbers = {count_of_even}")
#//// QN 59 \\\\
password = [random.choice(letters) for i in range(5)]
random.shuffle(password)
final_password = ""
for i in password:
    final_password += i
print(f"Your Generated password is: {final_password}")
#//// QN 60 \\\\
digits = ['0','1','2','3','4','5','6','7','8','9']
password = [random.choice(digits) for i in range(3)] + [random.choice(letters) for i in range(5) ]
random.shuffle(password)
print(f"Your Generated password is: {''.join(password)}")
#//// Method 2 \\\\
final_password = ""
for i in password:
    final_password += i
print(f"Your Final Generated password is: {final_password}")




