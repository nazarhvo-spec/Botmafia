import emoji

def show_emoji():
    """Перетворює короткий код на emoji."""
    print("Emoji:", emoji.emojize("Python :snake: :rocket:", language="alias"))
