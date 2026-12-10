# define the Helper Function:
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32
# Define the Director Function (main)


def main():
    celsius_number = float(input("Degrees in Celsius: "))
    fahrenheit = celsius_to_fahrenheit(celsius_number)
    print(f"Temperature in Fahrenheit: {fahrenheit:.1f}°F")


main()
