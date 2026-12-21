import re


def count_ai(text):
    matches = re.findall(r"\bai\b", text, re.IGNORECASE)
    return len(matches)


def main():
    text = input("Text: ")
    print(count_ai(text))


if __name__ == "__main__":

    main()
