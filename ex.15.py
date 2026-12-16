def gran(a, b):
    if a > b:
        return a
    else:
        return b

a = int(input("Primer número: "))
b = int(input("Segon número: "))

print("El número més gran és:", gran(a, b))