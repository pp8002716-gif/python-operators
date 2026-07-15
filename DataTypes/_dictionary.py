"""
Python Dictionary
"""

student = {
    "name": "Hinata",
    "age": 22,
    "course": "Python"
}

print("Dictionary:", student)

print("\nCreation")
print(student)

print("\nAccessing Values")
print(student["name"])

print("\nUpdating")

student["age"] = 23
print(student)

student["city"] = "Bangalore"
print(student)

print("\nBuilt-in Methods")

print("Keys:", student.keys())

print("Values:", student.values())

print("Items:", student.items())

print("Get:", student.get("course"))

student.update({"course": "Python Full Stack"})
print(student)

student.pop("city")
print(student)

print("Length:", len(student))