
tickets = [
    "Open",
    "Closed",
    "Pending",
    "Open",
    "Closed",
    "Open",
    "Pending",
    "Closed"
]


count = 0
for ticket in tickets:
    if ticket == "Open":
        count += 1

print( "Open tickets:", count)