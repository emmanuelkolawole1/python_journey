class TokenWallet:
    def __init__(self, capacity=1000):
        if capacity < 0:
            raise ValueError("Capacity cannot be negative")
        self.capacity = capacity
        self.balance = 0

    def __str__(self):
        return f"Tokens: {self.balance}/{self.capacity}"

    def add_tokens(self, amount):
        if amount < 0 or self.balance + amount > self.capacity:
            raise ValueError("Incorrect amount")
        self.balance += amount

    def spend_tokens(self, amount):
        if amount < 0 or amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= amount


def main():
    wallet = TokenWallet(500)
    wallet.add_tokens(300)
    wallet.spend_tokens(100)
    print(wallet)


if __name__ == "__main__":
    main()
