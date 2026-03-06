import json

def load_incident(file_path):
    with open(file_path, "r") as f:
        if file_path.endswith(".json"):
            return json.load(f)
        else:
            return f.read().splitlines()
