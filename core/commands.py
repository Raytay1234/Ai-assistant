def handle_command(text):
    text = text.lower()

    if "hello" in text:
        return "Hello sir."

    if "your name" in text:
        return "I am Jarvis."

    if "time" in text:
        from datetime import datetime
        return datetime.now().strftime("%H:%M:%S")

    return "I didn't understand that."