from voice.wake_listener import listen_for_wake_word
from voice.listener import listen_loop
from voice.transcriber import transcribe
from voice.speaker import speak
from core.commands import handle_command


def main():
    print("\n🤖 Jarvis Online\n")

    speak("Jarvis online")

    while True:
        listen_for_wake_word()

        print("🎤 Activated...")

        for audio in listen_loop():

            text = transcribe(audio)

            if not text:
                continue

            print("You:", text)

            reply = handle_command(text)

            print("Jarvis:", reply)

            speak(reply)


if __name__ == "__main__":
    main()