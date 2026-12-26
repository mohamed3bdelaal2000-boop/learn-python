emoji_map = {
    ":)": "🙂",
    ":(": "🙁",
    "happy": "😊",
    "dog": "🐶",
    "love": "❤️"
}

text = input("Enter text: ")
words = text.split()
converted = [emoji_map.get(word.lower(), word) for word in words]

print(" ".join(converted))