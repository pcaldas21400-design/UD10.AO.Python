def superposicio(l1, l2):
    for e in l1:
        if e in l2:
            return True
    return False

l1 = input("Primera llista (separada per espais): ").split()
l2 = input("Segona llista (separada per espais): ").split()

print("Hi ha superposició?", superposicio(l1, l2))
