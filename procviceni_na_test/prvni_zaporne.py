def prvni_zaporne(seznam):
    i = 0
    while i < len(seznam):
        if seznam[i] < 0:
            return seznam[i]
        i += 1
    return None





seznam = [2, -4, 10, 5, 3, 2, 13, 24, 1, -9]
print(f"První záporné číslo v seznamu: {prvni_zaporne(seznam)}")