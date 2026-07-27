import random

# Step 1: Predefined word list
words = ["apple", "tiger", "chair", "robot", "plant"]

# Step 2: Select random word
word = random.choice(words)

# Step 3: Initialize variables
guessed_letters = []
wrong_guesses = 0
max_attempts = 6

# Create display
display = ["_"] * len(word)

print("🎮 Welcome to Hangman Game!")
print("Guess the word letter by letter.")

# Step 4: Game loop
while wrong_guesses < max_attempts and "_" in display:
    
    print("\nWord:", " ".join(display))
    print("Wrong guesses left:", max_attempts - wrong_guesses)
    
    guess = input("Enter a letter: ").lower()
    
    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue
    
    guessed_letters.append(guess)
    
    # Check correct guess
    if guess in word:
        print("✅ Correct!")
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
    else:
        print("❌ Wrong guess!")
        wrong_guesses += 1

# Step 5: Result
if "_" not in display:
    print("\n🎉 Congratulations! You guessed the word:", word)
else:
    print("\n💀 Game Over! The word was:", word)