def longitud(x):
    comptador = 0
    for e in x:
        comptador += 1
    return comptador

cadena = input("Escriu una cadena: ")
print("La longitud de la cadena és:", longitud(cadena))

llista = input("Escriu els elements de la llista separats per espais: ").split()
print("La longitud de la llista és:", longitud(llista))