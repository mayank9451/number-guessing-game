import random

def guess_the_number():
    
    secret_number = random.randint(1, 100)
    attempts = 0
    user_guess = 0

    print("=" * 40)
    print("  Welcome to the Number Guessing Game!")
    print("=" * 40)
    print("I have picked a number between 1 and 100.")
    print("Try to guess it!")


    while user_guess != secret_number:
        try:
            
            user_guess = int(input("\nEnter your guess: "))
            attempts += 1

            if user_guess < secret_number:
                print("Too low! Try again.")
            elif user_guess > secret_number:
                print("Too high! Try again.")
            else:
                print(f"\n🎉 Congratulations! You guessed it!")
                print(f"The number was {secret_number}.")
                print(f"You found it in {attempts} attempts.")
                
                if attempts <= 5:
                    print("Rating: Amazing! 🏆")
                elif attempts <= 10:
                    print("Rating: Good job! 👍")
                else:
                    print("Rating: Keep practicing! 💪")

        except ValueError:
            print("Please enter a valid number.")

if __name__ == "__main__":
    guess_the_number()
