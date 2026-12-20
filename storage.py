# Data ko JSON files mein save aur load karna
import json


def load(filename, default):
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def save(filename, data):
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)
