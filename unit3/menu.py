from data import characters
from datafuncs import load_characters, add_character, save_characters

owned_characters = load_characters()

while True:
    character_name = input("Enter a genshin character (or 'show' or 'quit'): ").strip()
    if character_name.lower() == "quit":
        break
    if character_name.lower() == "show":
        if owned_characters:
            for name, details in owned_characters.items():
                print(f"{name}: constellation {details['owned']}")
        else:
            print("No characters owned yet.")
        continue

    matches = []
    for name in characters:
        if name.lower() == character_name.lower():
            matches = [name]
            break
        if len(character_name.split()) == 1 and character_name.lower() in name.lower().split():
            matches.append(name)

    if len(matches) == 1:
        for name in matches:
            if name in owned_characters:
                print(f"Error: {name} is already in the saved characters.")
                continue

            print(f"{name} is in the list.")
            while True:
                constellation = input("Enter their constellation (0 through 6): ").strip()
                if constellation in ("0", "1", "2", "3", "4", "5", "6"):
                    try:
                        add_character(owned_characters, name, constellation)
                    except ValueError as error:
                        print(f"Error: {error}")
                    break
                print("Please enter a number from 0 through 6.")
    else:
        print(f"{character_name} is not in the list.")
        if len(matches) > 1:
            print(False)
