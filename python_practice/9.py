# 9. Write a Python program that prompts the user to enter a number. 
# The program should determine whether the number is prime or not. 
# If the number is prime, print "The number is prime." Otherwise, print
#  "The number is not prime." Continue prompting the user until they enter "exit."
num=int()
choice=''
n=int()
count=int()
while choice!='exit':
    count=0
    num=int(input("enter a number"))
    n=num
    while n!=0:
        if num%n==0:
           count+=1
        
        n-=1
        
    if count ==2:
            print("Prime")
            choice=input("Type exit to quit, or press any key to continue")    
    else:
            print("Not prime")
            choice=input("Type exit to quit, or press any key to continue")
        


    
    
