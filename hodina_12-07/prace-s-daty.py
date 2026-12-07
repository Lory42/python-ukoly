# Funkce přímého přístupu k prvkům seznamu

def filtruj_primy_pristup(seznam):
    platne = []
    index = 0
    while index < len(seznam):
        prvek = seznam[index]
        if prvek >= 0:
            platne.append(prvek)
        index += 1
    return platne

def filtruj_primy_pristup_spatne(seznam):
    index = 0
    while index < len(seznam):
        prvek = seznam[index]
        if prvek < 0:
            seznam.pop(index)
        else:
            index += 1
    return seznam

def filtruj_fronta(seznam):
    pocitadlo = 1
    pocet = len(seznam)
    while pocitadlo < pocet:
        prvek = seznam.pop(0)                  # vybírej první na řadě prvek (FIFO = First in, first out)
        if prvek >= 0:
            seznam.append(prvek)
        pocitadlo += 1
    return seznam



s = [1, -5, -4, 5, 2, -3, -5, 0]
print("Původní seznam:", s)
print("Přímý přístup:", filtruj_primy_pristup(s))

s = [1, -5, -4, 5, 2, -3, -5, 0]
print("Přímý přístup špatně:", filtruj_primy_pristup_spatne(s))

s = [1, -5, -4, 5, 2, -3, -5, 0]
print("Fronta:", filtruj_fronta(s))
print("Původní seznam:", s)
