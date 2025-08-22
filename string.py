string= "My name is Peter"
print(string[11:])
# multiline string
string= """My name is Peter
I am 23 years old"""
print(string)

#concatenation
string1 = "hello"
string2 = "Peter"

print(2*string1 + " " + string2)

#length of string
print(len(string))

#string methods
string3= "My name is Peter"
print(string3.upper())
print(string3.lower())
print(string3.strip())
print(string3.replace("is", "are"))
print(string3.split(" "))
print(string3.split("e"))
print(string3.split("e", 1))
print(string3.find("e"))
print(string3.count("e"))
print("Peter" in string3)
print(string3[3:7]) # index 3 to 6
print(string3[3:]) # index 3 to end, 3 is included
print(string3[:7]) # index 0 to 6, 7 is not included
print(string3[-5:]) # index -4 to end
#0 and -0 are the same


# string formatting
name = "Peter"
age = 23
print("My name is {} and I am {} years old".format(name, age))
print("My name is {0} and I am {1} years old".format(name, age))
print(f"My name is {name} and I am {age} years old")

#Escape character
print("My name is Peter\nI am 23 years old")
print("My name is Peter\tI am 23 years old")


print(r"c\name")