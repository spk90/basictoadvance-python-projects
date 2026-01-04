import random


"SO this is a roll function where the min_value is 1 and max_value is 6"
def roll():
    min_value = 1
    max_value = 6
    roll = random.randint(min_value,max_value)

    return roll
'so over here we are using a while loop where we ask the user about the number of players. convert it into int'
while True:
    players = input('enter the number of players(2,4): ')
    if players.isdigit():
        players=int(players)
        if 2<= players <= 4:
            break
        else:
            print("Invalid, must be in between 2-4 players")
    else:
        print("invalid")
max_score = 50

players_scores = [0 for i in range(players)] 

print(players_scores)

while max(players_scores) < max_score:
    for i in range(players):
     
     current_score=0

     while True:
      should_roll = input('would you like to roll (y)? ')
      if should_roll.lower != "y":
         break

    value = roll()
    if value == 1:
        current_score = 0
        print("your turn is done")
    else:
        current_score += value
        print("you rolled a ", value)
    print('your score is ', current_score)
players_scores[i] == current_score
print(players_scores[i])

        


   

