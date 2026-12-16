def es_palindrom(paraula):
    return paraula == paraula[::-1]

paraula = input("Escriu una paraula: ")
print("És palíndrom?", es_palindrom(paraula))