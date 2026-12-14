import json
from pathlib import Path


DATA_FILE = Path(__file__).with_name("characters.json")


def load_characters():
    """
    Load characters from the JSON file.
    """
    if DATA_FILE.exists():
        try:
            with open(DATA_FILE, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            print("JSON corrupted.")
            return("corrupted")
    return {}


def save_characters(characters):
    """
    Save characters to the JSON file.
    """
    with open(DATA_FILE, "w") as file:
        json.dump(characters, file, indent=2)


def addedit_character(characters, name, constellation):
    """
    Add or edit a character and their constellation in the characters dictionary to the JSON file.
    """
    characters[name] = {"owned": int(constellation)}
    save_characters(characters)

def delete_character(characters, name):
    """
    Remove a character from the JSON file
    """
    if name in characters:
        del characters[name]
        save_characters(characters)
        return True
    return False
    