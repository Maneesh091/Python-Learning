import random # to create random numbers from a given set = {1,0,-1} or list = [-1,0,1]
'''
 1 for snake
-1 for water
 0 for gun
'''
computer = random.choice([-1,0,1]) # each element has a equal probabilty to be chosen
youStr = input("enter your choice: ")
youDict = {"s":1,"w":-1,"g":0} 
you = youDict[youStr]
reverseDict ={1:"Snake",-1:"Water",0:"Gun"}
print(f"you chose {reverseDict[you]} \nand computer chose {reverseDict[computer]}")
if(computer==you):
    print("Game is draw")

else: # better reaadablity 
    # if(computer == -1 and you == 0): -1
    #        print("you win")
    # elif(computer == 0 and you == -1): 1
    #         print("you loose")
    # elif(computer == 1 and you == 0): 1
    #        print("you win")
    # elif(computer == 0 and you == 1): -1
    #          print("you loose")
    # elif(computer == 1 and you == -1): 2
    #          print("you loose")
    # elif(computer == -1 and you == 1): -2
    #          print("you win")

    # else:
    #  print("something went wrong")
    
    # for optimazation 
    if((computer-you) == -1 or (computer-you) == 2 ):
          print("you lose")
    else:
         print("you win")