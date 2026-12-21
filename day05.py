'''loop, for loop'''
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)
scores = [100, 150, 180]
print(sum(scores))
print('////////////////////////////////////////////')
'''Accumulator'''
total = 0
for score in scores:
    total += score
    print(total)
print('Final sum =',total)
print('////////////////////////////////////////////')
student_marks = [45, 55, 71, 95, 98, 88, 61]
max_marks = 0
for marks in student_marks:
    if marks > max_marks:
        max_marks = marks
        print('     Marks->',max_marks)
print(f"Maximum marks: {max_marks}")
'''To find sum of AP using loop and range()'''
total = 0
for x in range(1,101):
    total += x
print('Sum of 1st 100 natural numbers =',total)
print('////////////////////////////////////////////')
ap_sum = 0
for x in range(3, 277, 7):
    ap_sum += x
    print(        f"steps of calculating sum: {ap_sum}")
print(f"Sum of the above AP = {ap_sum}")
