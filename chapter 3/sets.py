# set is a collection of non repetative elements 
s = set() # dont use s = {} as it will make an empty dictionary
  # no repetition allowed are unordered and can not be accessed by index 
print(len(s))

s.add(3)
s.add(2)
print(s,type(s))
s.add("maneesh")
print(s)
print(len(s))

# opeartion 
print(len(s))
print(s.remove(2))
print(s.pop()) #remove an arbitarary elemnts from set and return it 
print(s)

s.clear()
print(s)

s1  = {2,6,8}


s1.union({9,5})
print(s1)