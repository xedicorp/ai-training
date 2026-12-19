import json

answer= "I am not sure how to sort this one."

try:
    data = json.loads(answer)
except json.JSONDecodeError:
    data = "json error: could not decode string"

print(data)