# 1. Create a Python program that prompts the user to enter their age. 
# If the age is less than 18, print "You are a minor." If the age is 
# between 18 and 60, print "You are an adult." For ages over 60, print 
# "You are a senior citizen." The program should continue until the user 
# inputs "stop."
choice=""
while choice!='stop':
  age=int(input("Enter your age"))
  if age < 18:
    print("You're a minor")
  elif age > 18 and age < 60:
    print("You are an adult.")
  else:
    print("you're a senior citizen")
  choice=input("Shall we continue? (continue/stop)")
