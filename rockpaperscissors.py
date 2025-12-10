import random

options = ['rock', 'paper', 'scissors']

while True:
    user_input = input("please enter rock/paper/scissors or q to quit").lower()
    if user_input == "q":
        break
    if user_input not in options:
        print("no no no")
        continue

    random_pick= random.randint(0,2)
    computer_pick = options[random_pick]

    if user_input== "rock" and computer_pick == "scissors":
        print("You won")
    elif user_input== "scissors" and computer_pick == "paper":
        print("You won")
    elif user_input== "paper" and computer_pick == "rock":
        print("You won")
    else:
     print("You lost booooo")
     break


