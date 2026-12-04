import random

print("Rock Paper Scissors - Made by Kaido!")

choices = ["rock", "paper", "scissors"]
computer = random.choice(choices)
player = input("Choose rock / paper / scissors: ")

print("Computer chose:", computer)
print("You chose:", player)

if player == computer:
    print("Draw!")
elif (player == "rock" and computer == "scissors") or (player == "paper" and computer == "rock") or (player == "scissors" and computer == "paper"):
    print("You Win! You are a champion!")
else:
    print("You Lose! Try again!")
