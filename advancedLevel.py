# count frequency of characters
text = "Hello"
freq = {}

for char in text:
    if char in freq:
        freq[char] += 1
    else:
        freq[char] = 1
print(freq)            

# find key with maximum value
marks = {"math": 85, "hindi": 89, "so.sci": 95}
max_key = max(marks, key=marks.get)
print(max_key)

# sort dict by keys
data = {"b": 2, 'a': 1, "c": 3}
for key in sorted(data):
    print(key, data[key])

# Nested dictonary
student = {
    "s1": {"name":"Priya", "age": 24},
    "s2": {"name":"Sonu", "age": 25}
}
print(student["s1"]["name"])

# clear dict
student.clear()
print(student)