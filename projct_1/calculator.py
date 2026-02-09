a = float(input("Enter First Number: "))
op = input("Enter an operator (+, -, *, /, %): ")
b = float(input("Enter Second Number: "))


if op == "+" :
    print(f"Sum: {a+b}")
elif op == "-" :
    print(f"Sub: {a-b}")
elif op == "*" :
    print(f"Mul: {a*b}")
elif op == "/" :
    if b == 0 :
        print("Invalid Second Number!")
    else:
        print(f"Div: {a/b}")
elif op == "%" :
    if b == 0 :
        print("Invalid Second Number!")
    else:
        print(f"Reminder: {a%b}")
else:
    print("Wrong operator")
    print("Supported operator (+, -, *, /, %)")
