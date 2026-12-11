from data import characters

while True:
    character_name = input("Enter a genshin character (or 'quit' to stop): ").strip()
    if character_name.lower() == "quit":
        break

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
    else:
        print(f"{character_name} is not in the list.")
        if len(matches) > 1:
            print(False)
