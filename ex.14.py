def llegir(text):
    n = input(text)
    if "." in n:
        return float(n)
    else:
        return int(n)

op = input("Operació (+, -, *, /, //, %, **, base): ")

if op == "base":
    base = int(input("Base del número (2, 8, 10, 16): "))
    num = int(input("Número: "), base)
    print("Binari:", bin(num))
    print("Octal:", oct(num))
    print("Decimal:", num)
    print("Hexadecimal:", hex(num))
else:
    a = llegir("Primer número: ")
    b = llegir("Segon número: ")

    if b == 0 and (op == "/" or op == "//" or op == "%"):
        print("No es pot dividir entre zero")
    elif op == "+":
        print(a + b)
    elif op == "-":
        print(a - b)
    elif op == "*":
        print(a * b)
    elif op == "/":
        print(a / b)
    elif op == "//":
        print(a // b)
    elif op == "%":
        print(a % b)
    elif op == "**":
        print(a ** b)
    else:
        print("Operació no vàlida")