from data import characters

character_name = input("Enter a Genshin Impact character: ").strip()

for name in characters:
    if name.casefold() == character_name.casefold():
        print(f"{name} is in the list.")
        break
else:
    print(f"{character_name} is not in the list.")
