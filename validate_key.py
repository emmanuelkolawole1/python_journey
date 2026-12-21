import re


def is_valid_key(key):
    if re.search(r"^sk-(?:live|test)-[A-Z]{4}-\d{4}$", key):
        return True
    else:
        return False


def redact_keys(text):
    scrubbed = re.sub(
        r"\bsk-(?:live|test)-[A-Z]{4}-\d{4}\b", "[REDACTED]", text)
    return scrubbed


def main():
    key = input("Key: ")
    print(is_valid_key(key))
    log = input("Log: ")
    print(redact_keys(log))


if __name__ == "__main__":
    main()
