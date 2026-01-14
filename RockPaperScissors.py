from random import choice

x = input("How many rounds do you want to play?")
x = int(x)
choices =  ["Rock","Paper","Scissors"]
wins = 0
ties = 0
loss = 0

winner = ""
while x>0:
    print(f"Welcome to Rock, Paper, Scissors, you have {x} games left")
    user = input("Rock, Paper, or Scissors?")
    computer = choice(choices)
    if user == computer:
        winner = "Nobody, you tied"
        ties += 1
    elif user == "Rock" and computer == "Paper":
        winner = "Computer"
        loss += 1
    elif user == "Rock" and computer == "Scissors":
        winner = "You"
        wins += 1
    elif user == "Scissors" and computer == "Rock":
        winner = "Computer"
        loss += 1
    elif user == "Scissors" and computer == "Paper":
        winner = "You"
        wins += 1
    elif user == "Paper" and computer == "Scissors":
        winner = "Computer"
        loss += 1
    else:
        winner = "You"
        wins += 1
    x -= 1
    print(f"You played {user}, the computer played {computer}.\nThe winner is {winner}!")

if x == 0:
    print(f"You won {wins} times, \nthe computer won {loss} times, \nand you tied the computer {ties} times.")
    x -= 1
