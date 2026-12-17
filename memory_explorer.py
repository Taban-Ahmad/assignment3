a = [1,2,3]
b = a
b.append(4)

print(a)
print(a is b)

a = [1,2,3,4]
c = [1,2,3,4]

print(a == c)
print(a is c)
x = None
print(x is None)