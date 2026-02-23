# create dict from user input
# student = {}
# student["name"] = input("Enter name: ")
# student["age"] = input("Enter age: ")
# print(student)

# sum of values
marks = {"math": 80, "eng":70, "sci": 90}
total = sum(marks.values())
print("Total:", total)

# find maximum value
marks = {"math": 80, "eng":70, "sci": 90}
print(max(marks.values()))

# merge two dictionaries
d1 = {"a": 1, "b": 2}
d2 = {"c": 3, "d": 4}
d1.update(d2)
print(d1)

square = {x: x*x for x in range(1, 6)}
print(square)
