# Prompt the user for an email
email = input("Email: ")
# Strip any surrounding accidental whitespace
email = email.strip()
# Convert the entire email to lowercase
email = email.lower()
# Replace the "@" symbol with " [at] "
email = email.replace("@", " [at] ")
# Print the result prefixed with "Protected: ".
print("Protected:", email)
