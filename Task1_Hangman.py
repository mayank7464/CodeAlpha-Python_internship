import random
words = ["python", "coding", "computer", "program", "developer"]

# Select a random word
word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_attempts = 6
print("====================================")
print("       Welcome to Hangman Game!")
print("====================================")

while wrong_guesses < max_attempts:
    # Display current word
    display = ""

    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Wrong guesses:", wrong_guesses)
    print("Remaining attempts:", max_attempts - wrong_guesses)

    # Check winning condition
    all_guessed = True

    for letter in word:
        if letter not in guessed_letters:
            all_guessed = False
            break
    if all_guessed:
        print("\nCongratulations! You guessed the word:", word)
        break

    guess = input("Guess a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet.")
        continue

    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct guess!")
    else:
        print("Wrong guess!")
        wrong_guesses += 1

else:
    print("\nGame Over!")
    print("The correct word was:", word)