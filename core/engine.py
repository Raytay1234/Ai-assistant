import requests
from core.memory import add_memory, get_memory

SYSTEM_PROMPT = """
You are Jarvis, a production-grade AI assistant.
You are concise, intelligent, and helpful.
You speak naturally like a real assistant.
No markdown. No long essays.
"""


def ask_jarvis(user_input):
    try:
        history = get_memory()

        context = ""
        for h in history:
            context += f"User: {h['user']}\nJarvis: {h['jarvis']}\n"

        prompt = f"""
{SYSTEM_PROMPT}

{context}

User: {user_input}
Jarvis:
"""

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            },
            timeout=60
        )

        data = response.json()
        reply = data.get("response", "I couldn't generate a response.")

        add_memory(user_input, reply)

        return reply.strip()

    except Exception:
        return "I'm having trouble connecting to the AI engine."