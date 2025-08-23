x = 0

if x>0:
    print("x is positive")
elif x<0:
    print("x is negative")
else:
    print("x is zero")


# while loop
# With the while loop we can execute a set of statements as long as a condition is true.
x = 0
while x<5:
    print(x)
    x+=1

# With the break statement we can stop the loop even if the while condition is true:

x = 1
while x<6:
    print(x)
    if x == 3:
        break
    x+=1

# With the continue statement we can stop the current iteration, and continue with the next

a = 0
while a<6:
     a+= 1
     if a == 3:
        continue
     print(a)    # 1 2 4 5
# if we 0  then increment by 1 at the end before printing
a = 0
while a < 6:
    if a == 3:
        a += 1
        continue
    print(a)
    a += 1  # 0 1 2 4 5

    

# With the else statement we can run a block of code once when the condition no longer is true:



# for loop
for x in range(5):
    print(x) # 0 1 2 3 4


#The range() function returns a sequence of numbers, starting from 0 by default, and increments by 1 (by default), and ends at a specified number.
for i in range(2):
    print('Hello Peter')

# looping through string
for x in "banner":
    print(x)

# starting from 1 to 10
for x in range(1, 11):
    print(x)

# break and continue
fruits = ["apple", "melon", "banana", "kiwi", "cherry"]
for x in fruits:
    if x == "banana":
        break
    print(x)

for x in fruits:
    if x == "banana":
        continue
    print(x)

for char in "banana":
    print(char.split(" "))  # there must be space between ""

# increment by 3
#range(start, stop, step) 
for x in range (2,16,2):
    print(x)  # 2 4 6 8 10 12 14 , 16 is not included because there is no 16 it will end at 15

#The else keyword in a for loop specifies a block of code to be executed when the loop is finished:

for x in range(6):
  print(x)
else:
  print("Finally finished!")

# The else block will NOT be executed if the loop is stopped by a break statement.

for x in range(4):
    if x == 3:
        print(x)
        break
else:
    print("Finally finished!")

# nested loop
adj = ["red", "big", "tasty"]
fruits = ["apple", "banana", "cherry"]

for x in adj:
    for y in fruits:
        print(x, y)

password = ""
password = input("Enter your password (at least 8 characters): ")

while len(password) <8:
    print("Password must be at least 8 characters long")
    break
else:
    print("Password is strong")