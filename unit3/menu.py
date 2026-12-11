from data import characters
from datafuncs import load_characters, save_characters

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
            print(f"{name} is in the list.")
            while True:
                constellation = input("Enter their constellation (0 through 6): ").strip()
                if constellation in ("0", "1", "2", "3", "4", "5", "6"):
                    characters[name]["owned"] = int(constellation)
                    owned_characters[name] = {"owned": int(constellation)}
                    save_characters(owned_characters)
                    break
                print("Please enter a number from 0 through 6.")
    else:
        print(f"{character_name} is not in the list.")
        if len(matches) > 1:
            print(False)
