# 2. Write a Python program that simulates waiting for a 
# specific vehicle, such as a "bus". The program should 
# repeatedly prompt the user to input the name of a vehicle. 
# If the input is not "bus", the program should print 
# "waiting" and continue. Once the user inputs "bus", the 
# program should print "finally the wait is over" and terminate the loop.
vehicle=''
while vehicle!="bus":
    vehicle=input("Enter the name of the vehicle")
    if vehicle.lower() != "bus":
        print("waiting...")
    else:
        print("finally the wait is over")
        break

    