def paraula_mes_llarga(llista):
    llarga = llista[0]
    for p in llista:
        if len(p) > len(llarga):
            llarga = p
    return llarga

llista = input("Paraules separades per espais: ").split()

print("La paraula mes llarga es:", paraula_mes_llarga(llista))