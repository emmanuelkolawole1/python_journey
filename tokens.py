due = 50
while due > 0:
    print(f"Due: {due}")
    token = int(input("Insert Token (25, 10, 5): "))
    if token in [25, 10, 5]:
        due -= token
change = abs(due)
print(f"Change Due: {change}")
