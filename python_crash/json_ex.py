import json

tickets = [
    {"id": 1, "customer": "Asha", "text": "I was charged twice for one order"},
    {"id": 2, "customer": "Ben", "text": "My parcel has not arrived"},
    {"id": 3, "customer": "Chen", "text": "Can I get a refund for the blue mug?"},
    {"id": 4, "customer": "Dara", "text": "How do I change my password?"},
    {"id": 5, "customer": "Eli", "text": "The parcel arrived but the box was crushed"},
]

# indent=2 keeps the saved file readable; the later lessons load it back
with open("tickets.json", "w") as f:
    json.dump(tickets, f, indent=2) 

print("wrote", len(tickets), "tickets")

with open("tickets.json") as f:
    tickets = json.load(f)
 
counts = {"tickets": len(tickets), "customers": [t["customer"] for t in tickets]}
 
with open("summary.json", "w") as f:
    json.dump(counts, f, indent=2)

with open("summary.json") as f:
    print(f.read())
 

