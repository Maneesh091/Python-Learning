friends = ["maneesh", "sachin", False ,34.3 ,34 ,True] # list is a collection(can be various types data) of items in a particular order.

print(friends[0])
print(friends[3])   #also can be slice(like string ) and methods can be used on list like append, insert, remove, pop, sort, reverse etc.

# but the main difference between list and string is not mutable but list mutable hoti hn 
friends[0] = "Virat" # unlike strings list are mutable, which means we can change the value of an item in a list.
print(friends[0]) # it will print manish because we have changed the value of first item in the list.

friends.append("Rohit") # append() method is used to add an item to the end of a list.
print(friends)

#List slicing: list slicing is used to access a range of items in a list.
#  it returns a new list containing the specified range of items. 

l1 = [12,3,4,5,2,7,6]
print(l1[1:4]) # it will print [3, 4, 5] because we have specified the range of items from index 1 to index 4 (not including index 4).
l1.sort() # sort() method is used to sort the items of a list in ascending order.
print(l1) # it will print [2, 3, 4, 5
l1.reverse() # reverse() method is used to reverse the order of items in a list.
print(l1) # it will print [7, 6, 5, 4
print(l1.remove(4)) # remove() method is used to remove the first occurrence of an item from a list.
print(l1)

l1.insert(2, 10) # insert() method is used to insert an item at a specified index in a list.
print(l1) # it will print [7, 6, 10, 5]
l1.pop()
print(l1) # pop() method is used to remove the last item from a list and return it. it will print [7, 6, 10]

# print(len(l1)) # len() function is used to find the length of a list. it will print 3 because there are 3 items in the list.

l1.pop(3)
print(l1) # it will print [7, 6, 10] because we have removed the item at index 3 from the list.

