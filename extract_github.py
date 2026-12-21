import re


def parse_github(text):
    github_url = re.search(
        r"https?://(?:www\.)?github\.com/([a-zA-Z0-9-]+)", text)
    if github_url:
        username = github_url.group(1)
        return f"https://github.com/{username}"
    else:
        return None


def main():
    request = input("Bio: ")
    result = parse_github(request)
    if result:
        print(result)
    else:
        print("No Github link found")


if __name__ == "__main__":

    main()
