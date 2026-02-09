abc = input()
a, b, c, = abc.split(" ")
a = int(a)
b = int(b)
c = int(c)

x, y, z, = a, b, c,

if x > y :
    x, y = y, x

if x > z :
    x, z = z, x

if y > z :
    y, z = z, y

print(x)
print(y)
print(z)
print()
print(a)
print(b)
print(c)