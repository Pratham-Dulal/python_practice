# 3. Write a Python program that continuously prompts the user 
# to input a fruit name. If the input is "apple," the program 
# should print "You got it!" and stop. Otherwise, it should 
# display "Try again" and continue.
fruit=''
while fruit !='apple':
  fruit=input("enter the fruit name")
  if fruit.lower()!='apple':
    print("Try again")
  else:
    print("You got it right")
    break
  