import random

Roll = 'a'

while Roll != 'n':
    Roll = input("Shall I roll the dice? (y/n)").lower()
    if Roll == 'y':
        diceRoll1 = random.randint(1, 6)
        diceRoll2 = random.randint(1, 6)
        print(diceRoll1, diceRoll2)
    else:
        print("Invalid Value")
    
