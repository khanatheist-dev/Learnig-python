'''problem 1 sol.'''

student = {
    "name": "Ali",
    "age": 30,
    "course": "Python",
    "city": "Patna"
}
print(student["name"])
print(student["age"])
print(student["city"])
'''Problem 2 sol'''
student = {
    "name": "Ali",
    "age": 30
}
student["marks"] = 97
student["city"] = "Patna"
print(student)
'''Problem 3 Sol. '''
student = {
    "name": "Ali",
    "age": 20,
    "marks": 75
}
student["age"] = 21
student["marks"] = 88
print(student)
'''Problem 5 Sol'''
student = {
    "name": "Ali",
    "age": 30,
    "city": "Patna",
    "marks": 88
}
for data in student:
    print(data)
'''Problem 6'''
for key, value in student.items():
    print(f"{key}: {value}")
# Problem 7 Sol
marks = {
    "Math": 85,
    "Physics": 78,
    "Chemistry": 92,
    "English": 74
}
total_marks = 0
for key in marks:
    print(key)
    print(marks[key])
    total_marks += marks[key]
average_marks = total_marks/len(marks)
print(f"Total marks = {total_marks}")
print(f"Average Marks = {average_marks}")
# Problem 8 Sol
numbers = [ 1, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4]
frequency = {}
for i in numbers:
    if i not in frequency:
        frequency[i] = 1
    else:
        frequency[i] += 1
for key, value in frequency.items():
    print(f"{key}: {value}")
#Problem 9 Sol
sentence = "python is easy and python is powerful"
words = sentence.split() #output = ['python', 'is', 'easy', 'and', 'python', 'is', 'powerful']
words_in_dict = {}
for word in words:
    if word not in words_in_dict:
        words_in_dict[word] = 1
    else:
        words_in_dict[word] += 1
print(words_in_dict)
for key, value in words_in_dict.items():
    print(f"{key}: {value}")
#Problem 10 Sol
report_card = {
    "student": "Reyan",
    "Math": 87,
    "physics": 89,
    "Chemistry": 93,
    "English": 77,
    "CS":97
}
total_marks = 0
for value in report_card.values():
    if isinstance(value,int):
        total_marks += value
report_card["total"] = total_marks
report_card["percentage"] = total_marks/500*100
result = "PASS" if total_marks >= 165 else "FAIL"
# if total_marks >= 165:
#     result = "PASS"
# else:
#     result = "FAIL"
report_card["Result"] = result

for key, value in report_card.items():
    print(f"{key}: {value}")







