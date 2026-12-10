import random
while True:
    try:
        n = int(input("What is n? "))
        if n > 0:
            break
    except ValueError:
        print("Please provide a positive value.")
        pass
secret = random.randint(1, n)
while True:
    guess = int(input("Guess: "))
    if guess < secret:
        print("Too small")
    elif guess > secret:
        print("Too large!")
    else:
        print("Just right!")
        break
