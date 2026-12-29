import random

words = ["python", "laptop", "college", "keyboard", "internet"]
word = random.choice(words)
guessed = []
wrong = 0

print("Welcome to Hangman!")

while wrong < 6:
    display = ""
    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "
    print("\nWord:", display)

    if "_" not in display:
        print("You win! The word was", word)
        break

    print("Wrong guesses left:", 6 - wrong)
    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter one letter only.")
    elif guess in guessed:
        print("You already guessed that letter.")
    else:
        guessed.append(guess)
        if guess in word:
            print("Correct!")
        else:
            wrong += 1
            print("Wrong!")
else:
    print("\nGame over! The word was", word)