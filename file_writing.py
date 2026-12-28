# Writing
# with open("notes.txt", "w") as f:
#     f.write("Learning Python is fun!\n")

# # Adding to the end
# with open("notes.txt", "a") as f:
#     f.write("Second line.\n")

# # Reading
# with open("notes.txt", "r") as f:
#     text = f.read()
# print(text)


import json


data = {"name": "Esi", "scores": [88, 92, 79]}

with open("data.json", "w") as f:
    json.dump(data, f, indent=2)

with open("data.json", "r") as f:
    loaded = json.load(f)

print(loaded["name"])
