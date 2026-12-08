d = {} # empty dictionary
marks  = {
    "shubh":100,
    "kartik":90,
    "rehman":34
}

print(marks,type(marks)) #dictionary is an unordered and mutables (also indexed) collection data with key value pair 

dict  = {
    "key" :"value",
    43 : 34,
    "list":[23,34,2,2,4],
    "name" : "maneesh",
     0 : "hareesh"
}

# accessing through keys
print((dict["key"]))
print(dict[43])
print(dict["list"])
# print(dict[list]) at here we did not access value through index over dict name we acces it with key name , it will tell the value with corresponsing key 

# methods in dictionary 
print(dict.items()) # returns a list of key value tuples 
print(dict.keys()) # returns a list of all keys in a dict 
print(dict)

dict.update({"age":34}) # update the dict with suupplied key value pairs
print(dict)

print(dict.get("name")) #also return the value with corresponding key 
print(dict.get("kamal")) # it will  give none as there is no any value with corresponsing key 

# the basic difference bw dict.get("key") and dict["key"] that first will give none and other will give an error