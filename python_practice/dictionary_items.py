choice=int(input("enter the number if operations you want to perform"))
collection={'a':1,'b':2,'c':3}
empty={}
word=set()
temp=set()
for i in range(1,choice +1):
    option =int(input("Enter your choice 1,2,3 or 4 to add, display, remove or exit"))
    if option==1:
        word=input("Enter the word")
        if word == collection.keys():
            print(f"{word} word already exists")
        else:
            meaning=input("enter the meaning of the word")
            collection[word]=meaning
    elif option==2:
     print(collection.items())
    elif option==3:
       temp=input("enter the word you want to remove")
       if temp in collection:
         collection.pop(temp)
       else:
          print("Word not found")
    elif option==4:
       print("Exit and stop")
       print(f"total collection = {collection}")
       break
    else:
       print("Invalid choice")

        

          
