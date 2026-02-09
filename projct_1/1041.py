
'''
If the point is at the origin, write the message "Origem".
If the point is at X axis write "Eixo X",
else if the point is at Y axis write "Eixo Y"
'''

xy = (input())
x,y = xy.split(" ")
x = float(x)
y = float(y)

if x == 0 and y == 0 :
    print("Origem")
elif y == 0 :
    print("Eixo X")
elif x == 0 :
    print("Eixo Y")
elif x > 0 and y > 0 :
    print("Q1")
elif x < 0 and y > 0 :
    print("Q2")
elif x < 0 and y < 0 :
    print("Q3")
elif x > 0 and y < 0 :
    print("Q4")