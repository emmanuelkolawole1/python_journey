plans = {
    "starter": 10.00,
    "pro": 25.50,
    "enterprise": 99.00,
    "custom": 150.00,
}
total = 0.0
while True:
    try:
        item = input("Plan: ").strip().lower()
        if item == "done":
            break
        total += plans[item]
        print(f"Current Total: ${total:.2f}")
    except KeyError:
        print("Unknown plan, ignored.")
    except EOFError:
        break
print(f"Final Bill: ${total:.2f}")
