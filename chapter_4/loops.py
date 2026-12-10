# loops are used to excute the some block of code many times

# print("hello world")
# print("hello world")
# print("hello world")
# print("hello world")
# print("hello world")

for i in range(5):  # here they range from 0 to 4
    print(i, "hello world")

for i in range(1, 7, 4):  # here they range from 0 to 4 with one-step gaps
    print(i, "this is range variation")

for i in range(3, 6):  # here they range from 3 to 5
    print(i, "welcome maneesh singh")

i = 1
while(i<11): # you must be sure to alter the value of i in code block to exit from the block 
    print(i)
    i+=1


l1 = ["ram" ,"surabhi","rishikesh","harendra" ,"harish"]
i=0
while(i<len(l1)):
     print(l1[i])
     i+=1

for j in l1: #also this can iterate over list and tupples
 print(j)

 t =(2,4,5,7,4)
for i in t:
 print(i)

l1.reverse()
for j in range(1,5):
    print(l1[j])

# break statemnt is used to terminate the loop from current iteration 
l2 = [1,4,5,7,4,"d",3,4,6]
for i in l2:
   print(i)
   if(type(i)==type("a")):
     break
# for i in range(1,101):
#    print(i)
#     if(i==65)
#      break
 
for i in range (50):
   if(i%3==0):
    continue # SKips those iteration when condition is true 
print(i)