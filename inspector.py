def is_even(n):
    return n % 2 == 0


def main():
    n = int(input("Enter an integer: "))
    if is_even(n):
        print("Number is even")
    else:
        print("Number is odd")
    if 1 <= n <= 100:
        print("In standard range (1 - 100)")
    elif n > 100:
        print("Above standard range")
    else:
        print("Below standard range")


main()
