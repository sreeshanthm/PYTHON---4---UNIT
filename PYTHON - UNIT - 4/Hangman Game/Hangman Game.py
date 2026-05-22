import random
words = ["python", "java", "apple", "mango", "computer"]

word = random.choice(words)
guessed = []
tries = 6

print("Welcome to Hangman!")

while tries > 0:
    display = ""

    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "
    print("\nWord:", display)

    if "_" not in display:
        print(" You Win! The word is:", word)
        break
    guess = input("Enter a letter: ").lower()

    if guess in guessed:
        print("Already guessed!")
        continue
    guessed.append(guess)
    if guess not in word:
        tries -= 1
        print("Wrong! Attempts left:", tries)
if tries == 0:
    print("You Lost! The word was:", word)
