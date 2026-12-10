text = input("Text: ")
output = ""
for char in text:
    if char.lower() not in "aeiou":
        output += char
print(output)
