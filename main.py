import random

choices = ["rock", "paper", "scissors"]

print("Welcome to Rock Paper Scissors!")

while True:
    user = input("Enter rock, paper, scissors or exit: ").strip().lower()

    if user == "exit":
        print("Thanks for playing!")
        break

    if user not in choices:
        print("Invalid choice. Try again.")
        continue

    computer = random.choice(choices)
    print("Computer chose:", computer)

    if user == computer:
        print("It's a tie!")
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        print("You won!")
    else:
        print("Computer won!")