import json
from pathlib import Path


DATA_FILE = Path(__file__).with_name("characters.json")


def load_characters():
    if DATA_FILE.exists():
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    return {}


def save_characters(characters):
    with open(DATA_FILE, "w") as file:
        json.dump(characters, file, indent=2)


def add_character(characters, name, constellation):
    """Add a character once; raise ValueError if it is already owned."""
    if name in characters:
        raise ValueError(f"{name} is already in the saved characters.")

    characters[name] = {"owned": int(constellation)}
    save_characters(characters)
