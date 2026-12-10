while True:
    fraction = input("Fraction (X/Y): ")

    try:
        x_str, y_str = fraction.split("/")
        x = int(x_str)
        y = int(y_str)
        percentage = (x / y) * 100
    except (ValueError, ZeroDivisionError):
        pass
    else:
        if x > y or x < 0:
            continue
        if percentage <= 1:
            print("E")
        elif percentage >= 99:
            print("F")
        else:
            print(f"{round(percentage)}%")
        break
