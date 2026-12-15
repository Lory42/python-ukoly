def zdvojnasob_sude(seznam):
    i = 0
    while i < len(seznam):
        if seznam[i] % 2 != 0:
            seznam[i] *= 2
        i += 1
    return seznam


seznam = [2, -4, 10, 5, 3, 2, 13, 24, 1, -9]
print(f"Čísla ze seznamu dělitelné 2: {zdvojnasob_sude(seznam)}")