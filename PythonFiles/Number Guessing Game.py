import random

Number_To_Guess = random.randint(1, 100) # Random number to be guessed.
while True:
    try: # Use try loop for handling an error when the user_input is not an integer
        Guess = input("Guess the number between 1 and 100: ") # Make the user guess the number and store in a variable
        User_Guess = int(Guess)
        if User_Guess > Number_To_Guess:
            print("Too High!")
        elif User_Guess < Number_To_Guess:
            print("Too Low!")
        else:
            print("Congratulations, You guessed the number.")
            break
    except ValueError:
        print("Please enter a valid number")
 
    
        
    