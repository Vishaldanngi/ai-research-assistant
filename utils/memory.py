import json

MEMORY_FILE = "data/research_memory.json"


def save_research(state):

    try:
        with open(MEMORY_FILE, "r") as f:
            data = json.load(f)
    except:
        data = []

    entry = {
        "query": state.query,
        "report": state.final_report
    }

    data.append(entry)

    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f, indent=2)