choice = input(
    "Do you want to (A)dd an idea or (V)iew ideas? ").strip().lower()
if choice == "a":
    idea = input("Enter idea: ")
    with open("ideas.txt", "a") as file:
        file.write(f"{idea}\n")
elif choice == "v":
    try:
        with open("ideas.txt", "r") as file:
            ideas = []
            for line in file:
                ideas.append(line.rstrip())
    except FileNotFoundError:
        print("No ideas saved yet!")
    else:
        for number, idea in enumerate(sorted(ideas), start=1):
            print(f"{number}. {idea}")
