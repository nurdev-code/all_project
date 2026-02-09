abc = input()
A, B, C = abc.split(" ")

A = float(A) #x
B = float(B) #y
C = float(C) #Z

if A < B :
    A, B = B, A
if A < C :
    A, C = C, A
if B < C :
    B, C = C, B

if A >= B + C :
    print("NAO FORMA TRIANGULO")
elif A**2 == B**2 + C**2 :
    print("TRIANGULO RETANGULO")
elif A**2 > B**2 + C**2 :
    print("TRIANGULO OBTUSANGULO")
elif A**2 < B**2 + C**2 :
    print("TRIANGULO ACUTANGULO")

if A == B and B == C :
    print("TRIANGULO EQUILATERO")
elif A == B or B == C :
    print("TRIANGULO ISOSCELES")


