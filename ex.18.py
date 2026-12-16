def es_vocal(c):
    return c in ["a", "e", "i", "o", "u", "A", "E", "I", "O", "U", "à", "è", "é", "í", "ï", "ò", "ó", "ú", "ü"]

c = input("Escriu un caràcter: ")
print("És vocal?", es_vocal(c))