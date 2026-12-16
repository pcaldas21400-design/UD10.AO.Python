def gran(a, b):
    if a > b:
        return a
    else:
        return b

def gran_de_tres(a, b, c):
    return gran(gran(a, b), c)

a = int(input("Primer número: "))
b = int(input("Segon número: "))
c = int(input("Tercer número: "))

print("El número més gran és:", gran_de_tres(a, b, c))