# Tuples are used to store multiple items in a single variable.
# Tuples are one of 4 built-in data types in Python used to store collections of data, the other 3 are List, Set, and Dictionary, all with different qualities and usage.
# Tuple items are ordered, unchangeable, and allow duplicate values.
# Tuples are written with round brackets.


# Create a Tuple
fruits = ("apple", "banana", "cherry")
print(fruits)
print(len(fruits))

# create tuple with one item
fruits = ("apple",) # note the comma
print(fruits)
print(type(fruits))

# A tuple can contain different data types:
fruits = ("apple", "banana", "cherry", 1, 2, 3.14, True)
print(fruits)

# The tuple() Constructor
# It is also possible to use the tuple() constructor to make a tuple

fruits = tuple(("apple", "banana", "cherry")) # note the double round-brackets
print(fruits)

# Access item

my_tuple = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print(my_tuple[1])
print(my_tuple[-1])
print(my_tuple[2:5]) # 3,4,5 , index 2 is included and index 5 is excluded
print(my_tuple[:4]) # 1,2,3,4
print(my_tuple[5:]) # 6,7,8,9,10

 # This example returns the items from index -4 (included) to index -1 (excluded)

thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(thistuple[-4:-1])

# check if item is present
if "apple" in thistuple:
    print("Yes, 'apple' is in the fruits tuple")

# tuples are unchangeable but we can convert the tuple into a list and change the list

x = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
y = list(x)
y[0] = 20
y.append(30)
y.remove(10)
del y[3]
x = tuple(y)
print(x)

# add tuple to a tuple

x = ("apple", "banana", "cherry")
y = ("orange",)
z = x + y
print(z)

# creating a new tuple with modified content

my_tuple = (1, 2, 3, "hello", 3.14, True)
new_tuple = my_tuple + (5, "world")
print(new_tuple)
 
# unpack tuple

fruits = ("apple", "banana", "cherry")

a, b, c = fruits
x, *y = fruits
print(a, b, c)
print(x, y)

# weird thing about tuple

x = 1, 2, 3, 4
print(type(x)) # tuple

x = 1
print(type(x)) # int

x = (1,) # or just 1,
print(type(x)) # tuple

#  iterating over a tuple

fruits = ("apple", "banana", "cherry")

for x in fruits:
    print(x)

this_tuple = ("apple", "banana", "cherry")
for i in range(len(this_tuple)):
  print(this_tuple[i])

this_tuple = ("apple", "banana", "cherry")
i = 0
while i < len(this_tuple):
  print(this_tuple[i])
  i = i + 1

# join two tuples

tuple1 = ("a", "b" , "c")
tuple2 = (1, 2, 3)
tuple3 = tuple1 + tuple2
print(tuple3)

# tuple methods

fruits = ("apple", "banana", "cherry")

x = fruits.count("apple")
print(x)

x = fruits.index("banana")
print(x)
