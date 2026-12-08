list = []
print(len(list)) # it will print 0 because the list is empty.

tuple = () # tuple is a collection of items in a particular order. it is similar to list 
#but it is immutable which means we cannot change the value of an item in a tuple.

tuples = (1,2,3,4,5,5) # tuple can be created using parentheses () and items can be of various data types.
print(tuples[0]) # it will print 1 because we have accessed the first item of the tuple using index 0.
print(tuples[1:4]) # it will print (2, 3, 4) because we have accessed the items from index 1 to index 4 (not including index 4) using slicing.
print(tuples[-1]) # it will print 5 because we have accessed the last item of the tuple using negative index -1.
print(tuples[-3:-1:2]) # it will print (3, 4) because we have accessed the items from index -3 to index -1 (not including index -1) using negative slicing.
print(len(tuples)) # it will print 5 because there are 5 items in the tuple.
print(tuples.count(2)) # it will print 1 because there is only one occurrence of the item 2 in the tuple.
print(tuples.index(3)) # it will print 2 because the item 3 is at index 2 in the tuple.
# # it will give an error because we cannot change the value of an item in a tuple.

# operations in tuples caoncatentaion ,repeattaion, membership, iteration, slicing, indexing etc. can be done in tuples.
t1 = (2,3,4)
t2 = (5,6,7)
t3 = t1 + t2 # it will concatenate the two tuples and create a new tuple t3.
print(t3) # it will print (2, 3, 4, 5, 6, 7) because we have concatenated the two tuples t1 and t2.

repeated = t1*3 # it will repeat the tuple t1 three times and create a new tuple repeated.
print(repeated) # it will print (2, 3, 4, 2, 3, 4, 2, 3, 4) because we have repeated the tuple t1 three times.

# checking membership
print(3 in t1) # it will print True because the item 3 is present in the tuple t1.

# another operation
print(len(t2))
print("min of t2:" ,min(t2), "max of t2:" ,max(t2)) 

# unpacking in tuples 
tuple = (1,3,5,6)
a,b,c,d = tuple 
print(a,b,c,d)
print(type(a))