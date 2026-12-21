# Nested list in Dictionary
travel_log ={
    "France": ["Paris","Lille","Dijon"],
    "India": ["Mumbai","Agra","Kashmir"]

}
print(travel_log["France"]) # ["Paris","Lille","Dijon"]
print(travel_log["France"][1]) # Lille
#Nested list in a list
nested_list = ["a","b", ["c","d" ]]
print(nested_list[2][1]) # d
#Nested Dictionary in aDictionary
travel_log ={
    "France": {
        "cities":["Paris","Lille","Dijon"],
        "total_visits": 8
    },
    "India": {
        "cities": ["Mumbai","Agra","Kashmir"],
        "total_visits": 5
    }
}
print(travel_log["India"]["cities"]) # ["Mumbai","Agra","Kashmir"]
print(travel_log["India"]["cities"][2]) # Kashmir
# Problem 1 Sol
student = {
    "name": "Sameer",
    "subjects": ["Math","Physics","Chemistry"]
}
print(student["subjects"][1])
#Problem 2 Sol
numbers = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]
print(numbers[2][1])
#Problem 3 Sol
student = {
    "name": "Reyan",
    "marks": {
    "Math": 95,
    "Physics": 88,
    "Chemistry": 91
    }
}
print(student["marks"]["Physics"])
#Problem 4 Sol
travel_log = {
    "India": {
        "cities": ["Deli","Mumbai","Kashmir"]
    },
    "France":{
        "cities": ["Peris","Lille","Dijon"]
    }
}
print(travel_log["France"]["cities"][1])
#Prob 5 Sol
students = {
    "class_10":[
        {"name": "Rahul", "marks": 90},
        {"name": "Aman", "marks": 85},
        {"name": "Priya", "marks": 95}
    ]
}
print(students["class_10"][2]["name"])
#Prob 6 Sol
students = {
    "class_10": [
        {
            "name": "Rahul",
            "subjects": ["Math","Physics","Chemistry"]
        },
        {
            "name": "Aman",
            "subjects": ["English","Math", "Computer Science"]
        }
    ]
}
print(students["class_10"][1]["subjects"][2])
#prob 7 Sol
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print(matrix[2][0])
print(matrix[1][2])
#Prob 9 Sol
student ={
    "name": "Ali",
    "age": 30,
    "city": "Mumbai",
    "subjects": [
        "Math","Physics", "Chemistry","Biology","English","CS"
    ],
    "marks": {
        "Math": 92,
        "Physics": 90,
        "CS": 97
    }

}
print(student["name"])
print(student["city"])
print(student["subjects"][1])
print(student["marks"]["Math"])
#Prob 10 Sol
students = {
    "student_1": {
        "name": "Aman",
        "age": 25,
        "subjects": ["Math","Physics","CS"],
        "marks": {
            "math": 92,
            "Physics":88,
            "CS": 98
        },
    },
    "student_2": {
        "name": "Rahul",
        "age": 23,
        "subjects": ["Math","CS","Economics"],
        "marks": {
            "Math": 88,
            "CS": 90,
            "Economics": 78
        },
    },
    "student_3": {
        "name": "Priya",
        "age": 22,
        "subjects": ["Math","Economics","Statistics"],
        "marks": {
            "Math": 88,
            "Economics": 97,
            "Statistics": 80
        }
    }

}
print(students["student_1"]["name"])
print(students["student_2"]["subjects"][1])
print(students["student_3"]["marks"]["Math"])




