# Prompt the user for an article title
title = input("Title: ")
print("Title: " + title)
# remove accidental white space
title = title.strip()
# Tell me the title
print("Title:", title)
# Convert to lowercase
title = title.lower()
# Replace every space with a hyphen
title = title.replace(" ", "-")
print("Title: " + title.lower())
# Print the result prefixed with url
print("Title: " + "https://myblog.com/" + title)
