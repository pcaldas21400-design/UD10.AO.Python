def llegir(text):
    n = input(text)
    if "." in n:
        return float(n)
    else:
        return int(n)

a = llegir("Primer número: ")
op = input("Operació (+, -, *, /, //, %, **): ")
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