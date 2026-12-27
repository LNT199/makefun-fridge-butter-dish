"""A fridge keeps its owner's hiding places secret."""

entry = "Dan, for two years you've hidden emergency cash in my butter dish and the spare key in my egg tray; when Priya asked, 'Where's the key?' I kept my light off and said nothing."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
