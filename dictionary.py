# Dictionaries are used to store data values in key:value pairs.
#A dictionary is a collection which is ordered*, changeable and do not allow duplicates.
# As of Python version 3.7, dictionaries are ordered. In Python 3.6 and earlier, dictionaries are unordered.
# Dictionaries are written with curly brackets, and they have keys and values.

this_dict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}
print(this_dict)
print(this-dict["model"])

# Dictionaries cannot have two items with the same key:
this_dict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964, # this will not print
    "year": 2020

}
print(this_dict)
print(len(this_dict))  # 3

# The values in dictionary items can be of any data type:
this_dict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964,
    "year": 2020,
    "colors": ["red", "white", "blue"]
}
print(this_dict)
print(type(this_dict))

# It is also possible to use the dict() constructor to make a dictionary.

this_dict = dict(name = "John", age = 36, country = "Norway")
print(this_dict)

# nested dictionary
my_family = {
    "child1" : {
        "name" : "Emil",
        "year" : 2004
    },
    "child2" : {
        "name" : "Tobias",
        "year" : 2007
    },
    "child3" : {
        "name" : "Linus",
        "year" : 2011
    }
}
print(my_family)

# using list of tuples

tuple_list = [("name", "peter"), ("age", 20), ("gender", "male")]

my_dict = dict(tuple_list)
print(my_dict)

# Accessing Dictionary Items
this_dict = {
    "name":"Peter",
    "owner":"Ford Mustang",
    "model":"1964"
}

print(this_dict["name"])
# get keys
print(this_dict.keys())

# using get() method
print(this_dict.get("owner"))
print(this_dict.get("year")) # returns none
print(this_dict.get("year", "not found")) # returns not found

# iterating through keys

for key in this_dict:
    print(key)  # name owner model

for key in this_dict:
    print(f"{key}:{this_dict[key]}")

# iterating through values
for value in this_dict.values():
    print(value)

# iterating through both keys and values
this_dict = {
    "name":"Peter",
    "owner":"Ford Mustang",
    "model":"1964"
}

for key, value in this_dict.items():
    print(key, value)

for key, value in this_dict.items():
    print(f"{key}: {value}")

# Adding Dictionary Items
this_dict = {
    "name":"Peter",
    "owner":"Ford Mustang",
    "model":"1964"
}
# The items() method will return each item in a dictionary, as tuples in a list.
print(this_dict.items())

this_dict["year"] = 2020
print(this_dict)

# Add a new item using update()

this_dict.update({'color':'red'})
print(this_dict)

# Update Dictionary

this_dict["name"] = "Matt"
print(this_dict)

# update dictionary with another dictionary
this_dict.update({"year": 2021})
print(this_dict)

# update and add new items
this_dict.update(name = "Matt", color = "red")
print(this_dict)

# using setdefault to add items

this_dict.setdefault("city", "seoul")
print(this_dict)

# check if key exists

if "name" in this_dict:
    print("Yes, 'name' is one of the keys in this_dict")


# Remove Dictionary Items
this_dict = {
    "name":"Peter",
    "owner":"Ford Mustang",
    "model":"1964"
}

# using pop() it required at least on argument

this_dict.pop("model")
print(this_dict)

this_dict.popitem() # remove last item
print(this_dict)

# del keyword

del this_dict["name"]
print(this_dict)

# del keyword can completely delete the dictionary
del this_dict
print(this_dict) # this will raise an error because "this_dict" no longer exists

# clear() method empty the dictionary
this_dict = {
    "name":"Peter",
    "owner":"Ford Mustang",
    "model":"1964"
}

this_dict.clear()
print(this_dict)   # {}