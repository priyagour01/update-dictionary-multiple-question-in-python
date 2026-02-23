# Create and print dict
# create a dict with name, age and city.print it
student = {
    "name":"Priya Gour",
    "age": 24,
    "city":"Indore"
}
print(student)

# Access value
# print the  value of key "name"
stu = {
    "name":"Priya Gour",
    "age":24
}
print(stu["name"])

# Add new key
stu = {
    "name":"Cherry",
    "age": 24,
}
stu["course"] = "MSC(cs)"
print(stu)

# Update value
stu["age"] = 20
print(stu)

# delete key
del stu["age"]
print(stu)

# loop though dictionary
student1 = {
    "name":"Sonu Gour",
    "age": 25,
    "course": "ITI"
}
for key in student1:
    print(key)

# loops through values
student1 = {
    "name":"Sonu Gour",
    "age": 25,
    "course": "ITI"
}
for value in student1.values():
    print(value)

# loop through key-value
student1 = {
    "name":"Sonu Gour",
    "age": 25,
    "course": "ITI"
}
for key, value in student1.items():
    print(key, value)

# count total keys
student2 = {
    "name":"Sonu Gour",
    "age": 25,
    "course": "ITI"
}
print(len(student2))

# check key Exists or Not
student2 = {
    "name":"Sonu Gour",
    "age": 25,
    "course": "ITI"
}
if "name" in student2:
    print("key exists")