def main():
    tokens = get_integer("How many tokens do you need? ")
    print(f"Tokens confirmed: {tokens}")


def get_integer(prompt):
    while True:
        try:
            n = int(input(prompt))
        except ValueError:
            print("Not an integer. Please try again.")
        else:
            return n


main()
