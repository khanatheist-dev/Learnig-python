def show_square():
    print(4 * 4)
show_square()
def greet(name):  # Here 'name' is parameter
    print(f"Hello {name}")
greet("Ali")
greet("Reyan")
greet("Sameer")
greet("Anaya")    #Ali, Reyan, Sameer, Anaya are Argument
# Problem no 11
def square(number):
    return number * number
print(square(4))
print(square(7))
print(square(12))
# Qn 12 Sol
def double(number):
    return 2*number
print(double(4))
print(double(0))
print(double(-7))
# Qn 13 Solution
def show_city(city):
    print(f"{city} is Metro city of India")
show_city("Delhi")
show_city("Mumbai")
show_city("Chennai")
show_city("Kolkata")
show_city("Lucknow")
show_city("Hyderabad")
#QN 14 Solution
def introduce(name, age):
    print(f"Hello {name}, you are {age} years old")
introduce("Ali", 34)
introduce("Reyan", 8)
print("\n")
#QN 15 Solution
def report(Subject, Score):
    print(f"{Subject} , {Score}")
report("Maths :",95)
report("Physics :",80)
report("Chemistry :",70)
print("\n")
#QN 16 Solution
def add(x, y):
    return x + y
print(add(3,5))
print(add(10,-17))
print(add(0,0))
print("\n")
#QN 17 Solution
def average(a,b,c):
    return (a+b+c)/3
print(round(average(95,80,73), 2))
print("\n")
#Problem 18 => Write a function that accepts a price and a quantity, then prints the total cost. Use meaningful parameter names
def bill(quantity, price):
    return f"Your total bill is {quantity*price}"
print(bill(5,10))
print("***********************************************************************")
#] Problem 21 Write rectangle_area(length, width) that calculates and prints a rectangle's area. Test at least three pairs.
def rec_area(length,width):
    return f"Area of Rectangle is {length*width}"
print(rec_area(3,4))
print(rec_area(5,7))
print(rec_area(7,8))
print("***********************************************************************")
#Problem 22 Predict the exact output. Then switch the argument order and predict again
'''
def greet_with(name, location):
    print(f"Hello, {name}")
    print(f"You are in {location}")
greet_with("Delhi", "Mira") #out put => Hello Delhi you are in Mira
greet_with("Mira", "Delhi") #out put => Hello Mira you are in Mira
'''
#Problem 23, Rewrite the previous function call using keyword arguments so the intended name is Mira and the location is Delhi.
def greet_with(name="Mira", location="Delhi"):
    print(f"hello, {name}, you are in {location}")
greet_with("Mira", "Delhi")
greet_with(location="Delhi", name="Mira")
greet_with("Delhi", "Mira")
# Problem 24, Call this function with keyword arguments in a different order. Check that the output stays correct
'''
def student(name, subject, score):
    print(f"{name}: {subject} = {score}")
'''
def student(name = "Ali", subject = "Maths", score = 89):
    return (f"Name of Student {name}\n"
            f"{subject}: {score}")
print(student(subject="Maths", score= 89, name = "Ali"))
#] Problem 25, Correct the function call. Keep the positional argument before the keyword argument.
'''
def greet_with(name, location):
    print(name, location)
greet_with(name="Aman", "Patna")
'''
def greet_with(name, location):
    print(name, location)
greet_with(name="Aman", location="Patna")
#] Problem 26, Create convert_celsius(celsius) that prints Fahrenheit using F = (C * 9/5) + 32. Then call it with 0, 25, and 100.
def convert_celsius(celsius):
    return f"{celsius}°C in Fahrenheit = {celsius*9/5+32}F"
print(convert_celsius(38))
#] Problem 27
'''Create calculate(a, b, operation) that can add or subtract based on the supplied operation string. Use
if/elif.'''
def calculator(a, b, operation):
    if operation == "add":
        return a+b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a*b
    elif operation == "divide":
        if b != 0:
            return round(a/b,2)
        else:
            return "undefine"
print(calculator(5, 6, "divide"))


