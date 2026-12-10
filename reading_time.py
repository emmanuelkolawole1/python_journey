# Define a helper function
def estimate_minutes(words):
    return words/200
# Define a main() function


def main():
    words = int(input("How many words is your article? "))
    reading_time = estimate_minutes(words)
    print(f"Estimated reading time: {reading_time:.1f} minute(s)")


main()
