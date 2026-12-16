def gran_llista(llista):
    major = llista[0]
    for n in llista:
        if n > major:
            major = n
    return major

llista = []
for n in input("Números separats per espais: ").split():
    llista.append(int(n))

print("El nombre més gran de la llista és:", gran_llista(llista))