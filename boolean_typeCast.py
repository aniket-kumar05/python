x = True
y = False
a = not x
print(a) #  false
print(x and y)
print(x or y)
print(not x)
print(type(x))
print(type(y))


print(x is y)
print(x is not y)

print(x == y)
print(x != y)

print(x>y) #true


#type casting

x = 1
y = 2.0
z = 2

print(type(x))
print(type(y))
print(type(z))

x = float(x)
y = int(y)
z = str(z)

print(type(x))
print(type(y))
print(type(z))

num = 3
num1 = bool(num)
print(type(num1))