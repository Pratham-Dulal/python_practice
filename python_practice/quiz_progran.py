questions={'1':{'question':'Which is the largest mammel','options':{'a':'elephant','b':'rat','c':'eagle','d':'fish'},'correct_answer':'a'},
           '2':{'question':'Which is the largest cell','options':{'a':'nerve cell','b':'WBC','c':'RBC','d':'none of the above'},'correct_answer':'a'},
           '3':{'question':'Which is the smallest number','options':{'a':1,'b':2,'c':3,'d':4},'correct_answer':'a'},
           }
keys=list(questions.keys())
import random
shuffled_keys = list(random.shuffle(keys))
score=0
for i in shuffled_keys:
    print (questions[i]['question'])
    print (questions[i]['options'])
    ans=input("enter the correct option (a,b,c or d)")
    if ans == questions[i]["correct_answer"]:
        score += 1
    
print(f"The final result = {score} ")


