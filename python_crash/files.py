with open("notes.txt", "w") as f:
    f.write("Ticket 1: refund sent\n")
    f.write("Ticket 2: waiting on the courier\n")

with open("notes.txt", "a") as f:
    f.write("Ticket 3: password reset link sent\n")

with open("notes.txt") as f:
    print(f.read())
    