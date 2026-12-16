def majoredat(edat):
    if edat > 18:
        return "Es major d'edat"
    elif edat == 18:
        return "Te exactament 18 anys"
    else:
        return "No es major d'edat"
edat = int(input("Introdueix la teva edat: "))
print(majoredat(edat))