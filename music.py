import sys
import requests

if len(sys.argv) != 2:
    sys.exit("Please provide an artist name")
response = requests.get(
    "https://itunes.apple.com/search?entity=song&limit=5&term=" + sys.argv[1])
data = response.json()
for song in data["results"]:
    print(song["trackName"])
