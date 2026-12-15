def vsechna_kladna(seznam):
    i = 0
    while i < len(seznam):
        if seznam[i] <= 0:
            return False
        i += 1
    return True


seznam = [2, 4, 10, 5, 3, 2, 13, 24, 1, 9]
print(f"Kladná čísla: {vsechna_kladna(seznam)}")