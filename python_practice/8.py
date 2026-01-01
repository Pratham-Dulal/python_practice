# 8. Write a Python program that simulates a basic arithmetic quiz. 
# Generate two random numbers between 1 and 30 and ask the user to 
# provide the result of their multiplication. If the answer is correct, 
# print "Correct!" and generate a new question. If the answer is wrong, 
# print "Incorrect, try again." Allow the user to stop the quiz when the 
# user enters "exit"
import random
a=random.randint(1,30)
b=random.randint(1,30)
choice=''
while choice.lower()!='exit':
    print(f"what is the product of {a}*{b}")
    answer=int(input("Enter your answer:"))
    if answer== a * b:
        print("Correct answer")
        break
    else:
        choice=input("Enter exit to quit")


