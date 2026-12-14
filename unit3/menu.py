from data import characters
from datafuncs import load_characters, addedit_character

owned_characters = load_characters()

while True:
    character_name = input("Enter a Genshin character to add/edit (or 'show', 'delete', or 'quit'): ").strip()
    if character_name.lower() == "quit":
        break
    if character_name.lower() == "show":
        if owned_characters:
            for name, details in owned_characters.items():
                print(f"{name}: constellation {details['owned']}")
        else:
            print("No characters owned yet.")
        continue
    if character_name.lower() == "delete":
        del_name = input("Enter the name of the character to delete: ").strip()
        if del_name in owned_characters:
            del owned_characters[del_name]
            print(f"{del_name} has been deleted.")
        else:
            print(f"{del_name} is not in the list.")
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
            prompt = "Enter their constellation (0 through 6): "
            if name in owned_characters:
                prompt = "Enter their new constellation (0 through 6): "
            while True:
                constellation = input(prompt).strip()
                if constellation in ("0", "1", "2", "3", "4", "5", "6"):
                    addedit_character(owned_characters, name, constellation)
                    break
                print("Please enter a number from 0 through 6.")
    else:
        print(f"{character_name} is not in the list.")
        if len(matches) > 1:
            print(False)
