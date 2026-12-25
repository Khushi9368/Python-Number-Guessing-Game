# Guess the number

import random

target =  random.randint(1, 100)
print("---Welcome to the Number Guessing Game (1 to 100)---")

while True:
    user_choice = input("Guess a number or Quit(Q) : ")
    
    if user_choice.upper() == "Q":
        print("-----Game Over! The Number was:", target, "-----")
        break
    
    try:
        user_choice = int(user_choice)
    except ValueError:
        print("Invalid input! Please enter a valid number or Q to quit.")
        continue
    
    
    if user_choice == target:
        print("-----Correct Guess-----")
        break
    elif user_choice > target:
        print("Your number is too big, Guess smaller number")
    else:
        print("Your number is too small, Guess bigger number")