def is_wake_word(text):
    text = text.lower()
    return "jarvis" in text or "hey jarvis" in text