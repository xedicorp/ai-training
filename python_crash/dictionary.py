student = {
    "name": "Rohan",
    "age": 21,
    "city": "Jaipur"
}
print(student["name"])
student["age"] = 22
print(student["age"])
for key in student:
    print(key, ":", student[key])
    print(student.get("city"))