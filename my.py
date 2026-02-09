

# Read the four values corresponding to the x and y axes of two
# points in the plane,
# p1 (x1, y1) and p2 (x2, y2) and calculate the distance
# between them, showing four
# decimal places, according to the formula:
#
# Distance =
#
# Input
# The input file contains two lines of data. The first one
# contains two double
# values: x1 y1 and the second one also contains two double
# values with one digit
# after the decimal point: x2 y2.
# 1.0 7.0
# 5.0 9.0
#
# -2.5 0.4
# 12.1 7.3

import math

p1 = input()
p2 = input()

x1 , y1 = p1.split(" ")
x2 , y2 = p2.split(" ")

x1 = float(x1)
y1 = float(y1)

x2 = float(x2)
y2 = float(y2)

xx = math.pow((x2-x1), 2)
yy = math.pow((y2-y1), 2)

distance = math.sqrt(xx + yy)

print(f"{distance:.4f}")