word = input("Enter your word: ")
character = input("Enter your character: ")
count = 0
for letter in word:
    if character == letter:
        count += 1
print(f"The character {character} appears {count} times in the word {word}.")