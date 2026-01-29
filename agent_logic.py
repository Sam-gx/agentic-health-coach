import json
import datetime

DATA_FILE = "health_memory.json"

def load_memory():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_memory(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)

def tracker_agent(steps, calories):
    memory = load_memory()
    memory.append({
        "date": str(datetime.date.today()),
        "steps": steps,
        "calories": calories
    })
    save_memory(memory)
    return memory

def coach_agent(memory):
    steps = memory[-1]["steps"]

    if steps < 5000:
        return "Gentle", "Focus on consistency.", steps + 1000
    elif steps < 10000:
        return "Coach", "Good momentum. Push slightly.", steps + 500
    else:
        return "Challenger", "Optimize recovery.", steps + 250
