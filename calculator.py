def apply_discount(price, discount_percent):
    if price < 0:
        raise ValueError("Price cannot be negative")
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Invalid discount percentage")
    discounted_price = price - (price * (discount_percent/100))
    return round(discounted_price, 2)


def main():
    price = float(input("what is the price? "))
    discount_percent = float(input("what is the discount percent? "))
    print(apply_discount(price, discount_percent))


if __name__ == "__main__":
    main()
