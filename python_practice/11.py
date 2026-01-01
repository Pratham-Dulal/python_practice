# 12. Write a Python program that simulates a basic elevator system.
# The program should keep track of the elevator's current position and allow a user 
# to travel to different floors until they choose to exit.
# Requirements
# a.Starting State: The elevator should start on floor 1.
# b.Continuous Loop: Use a while loop to repeatedly ask the user for a destination floor.
# c.Input Handling: If the user enters 0, the program should print a goodbye message and terminate.
#  If the user enters something that isn't a number, handle the error gracefully so the program doesn't crash.
# d.Logic: If the target floor is higher than the current floor, print a â€˜Going upâ€™ message.
#  If the target floor is lower than the current floor, print a â€˜Going downâ€™ message.
#  If the user is already on the requested floor, inform them of that. 
# e.State Update: After "moving," update the current floor to the target floor 
# so the next movement starts from the new location.
current_floor = 1
print("Elevator is starting on floor 1.")

while True:
    try:
        destination = int(input("Enter destination floor (0 to exit): "))

        if destination == 0:
            print("Goodbye! Elevator system shutting down.")
            break

        if destination > current_floor:
            print("Going up...")
        elif destination < current_floor:
            print("Going down...")
        else:
            print("You are already on this floor.")

        # Update current floor
        current_floor = destination
        print(f"Elevator is now on floor {current_floor}.\n")

    except ValueError:
        print("Invalid input! Please enter a valid number.\n")