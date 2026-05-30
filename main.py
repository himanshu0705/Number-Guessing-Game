import random

difficulties = {
    "easy": {"range": 50, "attempts": 10},
    "medium": {"range": 100, "attempts": 7},
    "hard": {"range": 500, "attempts": 5},
}

while True:
    difficulty = input("Choose difficulty (easy, medium, hard): ").lower()
    if difficulty in difficulties:
        break
    print("Invalid difficulty. Please choose easy, medium, or hard.")

max_number = difficulties[difficulty]["range"]
max_attempts = difficulties[difficulty]["attempts"]
secret_number = random.randint(1, max_number)
attempt = 0
score = 100

print(f"Guess a number between 1 and {max_number}")
print(f"You have {max_attempts} attempts.")

while attempt < max_attempts:
    guess = int(input("Enter the guess: "))
    attempt += 1
    if guess == secret_number:
        print("Correct!")
        print("Attempts: ", attempt)
        print("Score: ", score)
        break

    score -= 10
    if guess > secret_number:
        print("Too high!")
    else:
        print("Too low!")

    remaining_attempts = max_attempts - attempt
    if remaining_attempts > 0:
        print("Attempts left: ", remaining_attempts)
else:
    print("Game over!")
    print("The correct number was: ", secret_number)
