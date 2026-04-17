memory = []


def add_memory(user, jarvis):
    memory.append({"user": user, "jarvis": jarvis})
    if len(memory) > 20:
        memory.pop(0)


def get_memory():
    return memory[-5:]