# fruits = ["mango", "pawpaw", "banana", "cocoa", "apple", "pineapple"]

# # print(fruits[0])      #mango (counting starts at 0 again!)
# # print(fruits[-1])     #banana (the last item)

# # fruits.append("pineapple")    #adds to the end  
# # fruits.remove("pawpaw")   #removes an item
# # print(len(fruits))      #how many items

# for i in fruits:
#     print("I like", i)
#     print()

# # if "cocoa" in fruits:
# #     print("yes")
# # else:
# #     print("no")

# print(sorted(fruits))

# print(fruits[1:3])


# student = {
#     "name": "Esi",
#     "age": 21,
#     "course": "Computer Science"
# }

# print(student["name"])
# student["age"] = 22     #change a value
# student["email"] = "esi@mail.com"     #add a new key

# for key,value in student.items():
#     print(key, ":", value)

# print(student.get("email"))



students = [
    {"name" : "Esi", "score" : 88},
    {"name" : "Yaw", "score" : 74},
    {"name" : "Abena", "score" : 91},
]

for s in students:
    print(f"{s['name']} : {s['score']}")









