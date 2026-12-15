def spocitej_vyskyty(seznam, hledane_cislo):
    i = 0
    pocet = 0
    while i < len(seznam):
        if seznam[i] == hledane_cislo:
            pocet += 1
        i += 1
    return pocet




hledane_cislo = -4
seznam = [2, -4, 10, 5, -4, 2, 13, -4, 1, -9]
print(f"Počet hledaného čísla: {spocitej_vyskyty(seznam, hledane_cislo)}")