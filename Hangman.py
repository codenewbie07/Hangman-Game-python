import random

def get_random_word():
    words = ["python", "hangman", "india", "developer", "keyboard", "program"]
    return random.choice(words)

def display_word(word, guessed_letters):
    return ' '.join([letter if letter in guessed_letters else '_' for letter in word])

def hangman():
    word = get_random_word()
    guessed_letters = set()
    attempts = 6

    print("🎮 Welcome to Hangman!")
    
    while attempts > 0:
        print("\nWord:", display_word(word, guessed_letters))
        guess = input("Guess a letter: ").lower()

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.add(guess)

        if guess in word:
            print("✅ Good guess!")
        else:
            print("❌ Wrong guess!")
            attempts -= 1

        if set(word).issubset(guessed_letters):
            print("\n🎉 You guessed the word:", word)
            break
    else:
        print("\n💀 Game over! The word was:", word)

if __name__ == "__main__":
    hangman()
