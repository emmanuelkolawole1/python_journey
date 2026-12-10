prompt = input("Inquiry: ")
prompt = prompt.strip().lower()

if prompt.startswith("billing") or prompt.startswith("refund"):
    print("Routed to: Finance Department")
elif prompt.startswith("error") or prompt.startswith("bug") or prompt.startswith("crash"):
    print("Rotuted to: Engineering Department")
elif prompt.startswith("help"):
    print("Routed to: General Customer Care")
else:
    print("Unrecognized inquiry. Routing to Human Agent.")
