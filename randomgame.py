import random

top_range = input("please insert a number: ")

if top_range.isdigit:
    top_range=int(top_range)
    if top_range <= 0:
        print("please enter a number more than 0")
        quit()

else:
    print("please enter a digit")

random_num = random.randint(0, top_range)
guesses = 0

while True:
    guesses += 1
    guess = input("Please enter a guess number")

    if guess.isdigit:
        guess= int(guess)
    else:
        print("plase enter a number")
    if guess==random_num:
        print("you gottt it")
        break
    else:
        print('ypu got it wrong')
        
        
    print(guesses)


    