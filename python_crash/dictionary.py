student = {
    "name": "Rohan",
    "age": 21,
    "city": "Jaipur",
  "fathername":""
}
print(student["name"])
student["age"] = 22
student["fathername"] = "Sohan"
print(student["age"])
for key in student:
    print(key, ":", student[key])
    print(student.get("city"))