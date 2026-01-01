# 6. Write a Python program that generates a random number 
# between 1 and 10 and prompts the user to guess the number. 
# The program should provide hints such as "guess higher" or 
# "guess lower" based on the user's input. Once the user guesses
# the correct number, the program should display the number of 
# attempts it took to guess the correct number.
import random
a=random.randrange(1,11)
count=0
guess=int()

while a!=guess:
    guess=int(input("Enter your guess between 1 to 10:"))
    count +=1
    if a == guess:
        print(f"You took {count} attempts to guess the number")
        break
    elif a<guess:
        print("Guess lower")
    elif a > guess:
        print("Guess higher")