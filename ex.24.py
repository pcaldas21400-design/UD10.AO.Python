def crear_punts(llista):
    for n in llista:
        print("." * n)

llista = []
for n in input("Números separats per espais: ").split():
    llista.append(int(n))

crear_punts(llista)