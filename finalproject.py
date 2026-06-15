import random

# Creating a dictionary for the movies and tips
movies = {
    "INCEPTION": [
        "Directed by Christopher Nolan.",
        "The tip is: Dreams."
    ],
    "PARASITE": [
        "South Korean movie.",
        "Social class differences."
    ],
    "GLADIATOR": [
        "Starring Russell Crowe.",
        "Ancient Rome."
    ],
    "MOONLIGHT": [
        "Won the Academy Award in 2017.",
        "Follows a young man's life through different stages."
    ],
    "WHIPLASH": [
        "A movie about music and perseverance.",
        "Drums"
    ],
    "INTERSTELLAR": [
        "Directed by Christopher Nolan.",
        "Space travel"
    ]
}
# Choosing a random movie from the list
movie = random.choice(list(movies.keys()))

# Creating our hidden movie
# Replancing " " for "_"
hiddenWord = []

for letter in movie:
    if letter == " ":
        hiddenWord.append(" ")
    else:
        hiddenWord.append("_")

# Creating number of maximum attempts, a list with the letters used, and how many tips have used
attempts = 3
usedLetters = []
tipsUsed = 0

print("=" * 40)
print("HANGMAN - IT'S MOVIE TIME!")
print("=" * 40)

# Starting the game. Let's now choose the letters to see what we got!!
while attempts > 0 and "_" in hiddenWord:

    print("\nMovie:", " ".join(hiddenWord))
    print(f"Attempts left: {attempts}")
    print(f"Letters used: {usedLetters}")

    print("\nChoose a letter, or type 'tip' to receive a hint")
    guess = input("Letter ->  ").upper()

    # We can use tips, to make the guesses easier. Can use two times.
    if guess == "TIP":

        if tipsUsed < 2:
            print(f"\n💡 Hint: {movies[movie][tipsUsed]}")
            tipsUsed += 1
        else:
            print("\nYou already used all your tries...")

        continue

    # Can't type more than one letter at time
    if len(guess) != 1 or not guess.isalpha():
        print("Type only one letter at a time!")
        continue
    # The same letter again... Really...
    if guess in usedLetters:
        print("Already used this letter!")
        continue

    # If it's a new letter, put it in the usedLetters list
    usedLetters.append(guess)

    # Now let's see if the letter is in the hidden word
    if guess in movie:
        # Yes, it is!
        for i in range(len(movie)):
            if movie[i] == guess:
                hiddenWord[i] = guess
        print("Correct! Keep going!")

    else:
        attempts -= 1
        # No, it's not
        print("Incorrect! Don't give up, let's go!")

# Noe let's see who won this time, human or machine
print("\n" + "=" * 40)

# YES, you did it!!!
if "_" not in hiddenWord:
    print("CONGRATULATIONS!!!!!! YOU WON!")
    print(f"The hidden movie was:{movie}")

# Next time for sure!
else:
    print("Sorry, you lost :(")
    print(f"The hidden movie was:{movie}")
    print("But, don't worry, you can always try again!")

print("=" * 40)
