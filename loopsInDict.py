# You can use a loop to access all keys and values in a dictionary.
# Dictionary ke sabhi key or value ko ek sath nikalne ke liye loop ka use kiya jata h
student = {
    "name": "Priya",
    "age": 22
}
for key, value in student.items():
    print(key, value)

student1 = {
    "course": "MCA",
    "semester": 3
}     
for key, value in student1.items():
    print(key, value)

# Only Keys
stu = {"name":"Chikuu", "age": 25, "city": "Bhopal"}
for key in stu:
    print(key)

# Only values
stu1 = {"name":"Chikuu", "age":25, "city":"Bhopal"}
for value in stu1.values():
    print(value)

# Add new data
stu["course"] = "MCA"
print(stu)

# Update values
stu["age"] = 26
print(stu)

# delete item
del stu["city"]
print(stu)

# Real Life example
employee = {
    "id":1,
    "name":"Cherry",
    "salary":250000
}
for key, value in employee.items():
    print(key, ":", value)