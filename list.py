
# Lists are used to store multiple items in a single variable. It is a data structure that is used to store multiple items in a single variable.
# Lists are one of 4 built-in data types in Python used to store collections of data, the other 3 are Tuple, Set, and Dictionary, all with different qualities and usage.
# List items are ordered, changeable, and allow duplicate values.


# Create a List
fruits = ["apple", "banana", "cherry"]
print(fruits)
print(len(fruits))

# Lists allow duplicate values:
fruits = ["apple", "banana", "cherry", "banana"]
print(fruits)

# mixed data types
fruits = ["apple", "banana", "cherry", 1, 2, 3.14, True]
print(fruits)
print(type(fruits))

# It is also possible to use the list() constructor when creating a new list.
fruits = list(("apple", "banana", "cherry")) # note the double round-brackets
print(fruits)

# Access Items
fruits = ["apple", "banana", "cherry"]
print(fruits[0])
print(fruits[-1]) # last item
print(fruits[-2]) # second last item

# slice is a way to get portion of list 

my_list = [1,2,3,4,5]
print(my_list[1:3]) # index 1 and 2 => index 3 is not included  2,3
print(my_list[1:]) # index 1 to end => index 0 is not included
print(my_list[:3]) #index 0 to 2 => index 3 is not included
print(my_list[:]) # all items
print(my_list[-3:]) # 3, 4, 5

# start:stop:step
my_list = [1,2,3,4,5,6,7,8,9,10]
print(my_list[0:10:3]) # 1, 4, 7, 10
print(my_list[0:10:2]) # 1, 3, 5, 7, 9

# update items
fruits = ["apple", "banana", "cherry"]
fruits[0] = "kiwi"
fruits[-1] = "pineapple"
print(fruits)

# add items
fruits = ["apple", "banana", "cherry"]
fruits.append("orange") # add to the end
fruits.insert(1, "lemon")
fruits.extend(["mango", "grape"])
print(fruits)

# remove items
fruits = ["apple", "banana", "cherry", "orange", "kiwi", "pineapple"]
fruits.remove("apple")
fruits.pop(1) # remove "banana"
fruits.pop() # remove "pineapple"
del fruits[-1]
print(fruits)


# join two list
list1 = ["a", "b", "c"]
list2 = [1, 2, 3]
list3 = list1 + list2
print(list3)

# copy list
list1 = ["a", "b", "c"]
list2 = list1.copy()
print(list2)

# clear list
list1 = ["a", "b", "c"]
list1.clear()
print(list1)

# nested list
list1 = ["a", "b" ,["c", "d"]]
print(list1[2][0])  # index 0 of index 2 this is ,["c", "d"] at index 2

# list methods
# append()	Adds an element at the end of the list
# clear()	Removes all the elements from the list
# copy()	Returns a copy of the list
# count()	Returns the number of elements with the specified value
# extend()	Add the elements of a list (or any iterable), to the end of the current list
# index()	Returns the index of the first element with the specified value
# insert()	Adds an element at the specified position
# pop()	Removes the element at the specified position
# remove()	Removes the first item with the specified value
# reverse()	Reverses the list
# sort()	Sorts the list

# 2d list
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]
print(matrix)
print(matrix[0][1]) # 2


# 3d
cube = [
    [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ],
        [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ],
        [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]
]
print(cube)

# for loop
fruits = ["apple", "banana", "cherry"]
for x in fruits:
    print(x)

number = [1, 2, 3, 4, 5, 6]
for x in range(len(number)):
    print(number[x])

for x in range(2, 6):
    print(x)

for x in range(2, 30, 3):
    print(x)

# while loop
number = [1, 2, 3, 4, 5, 6]

index = 0
while index < len(number):
    print(number[index])
    index += 1

# list unpacking

my_list = [1, 2, 3]

a, b, c = my_list

print(a, b, c)

# keep first element in one variable and rest in another
fruits = ["apple", "banana", "cherry"]

first, *rest= fruits
print(first)
 
print(rest)