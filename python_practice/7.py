# 7. Write a Python program that simulates a login system. The program 
# should prompt the user to enter a username and password. If both are 
# correct (e.g., username is "admin" and password is "1234"), 
# print "Login successful" and exit. If either is incorrect, 
# print "Invalid credentials, try again." Allow the user up to 
# 3 attempts before locking them out with the message "Too many failed attempts."
username=""
password=""
count=0
while count<3:
    username=input("ENter the username")
    password=input("Enter the password")
    if username.lower()=='admin' and password=='1234':
        print("Login Successful")
        break
    else:
        print(f"Try again.. attempt left :{ 2-count }")
        count+=1