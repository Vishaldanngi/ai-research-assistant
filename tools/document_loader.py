import os

def search_docs(query):
    notes = []

    for file in os.listdir("docs"):
        with open(f"docs/{file}") as f:
            text = f.read()

            if query.lower() in text.lower():
                notes.append(f"DOC: {file}")

    return notes