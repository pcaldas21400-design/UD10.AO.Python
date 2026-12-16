def sumar_llista(llista):
    total = 0
    for n in llista:
        total += n
    return total

def multiplicar_llista(llista):
    total = 1
    for n in llista:
        total *= n
    return total

llista = []
for n in input("Escriu els números separats per espais: ").split():
    llista.append(int(n))

print("La suma de la llista és:", sumar_llista(llista))
print("El producte de la llista és:", multiplicar_llista(llista))