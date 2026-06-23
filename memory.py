memory_store = {}

def save_memory(task, result):
    memory_store[task] = result

def get_memory():
    return memory_store