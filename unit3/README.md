## Genshin Impact character tracker
  

1. Run the program
2. Add your first character that you have by typing their name, and then to which constellation you have them too
> If you already have used the program, you'll already have owned characters in the JSON file, where "adding" them will instead edit their data
3. View and delete characters from your roster

Who this is for: anyone with a large number of characters (20+) in Genshin Impact where which characters you have can become hard to remember

An example record of a character in JSON looks like this:

```
"Bennett": {
    "owned": 1
  },
```

## How to run
run menu.py in this directory

## Feature requests/todo
1. Build best teams from my owned characters
2. Confirm before deleting
3. Best next characters to pull for algorithm
4. GUI version
5. Honkai: Star Rail edition

## AI
For this project, I used GPT-6.1 Terra to fetch the list of characters from Genshin Impact and write it into data.py, because that's a very tedious manual process. It generated using a webfetch the rest of dictionary of all the characters once i designed the dictionary's skeleton with just one entry.
I also used GitHub Copilot's autocomplete to write some lines that it correctly predicted were the next thing that I'd want to write.
