def prvni_vetsi_nez(seznam, prah):
    i = 0
    while i < len(seznam):
        if seznam[i] > prah:
            return seznam[i]
        else:
            i += 1
    return None


prah = 10
seznam = [2, -4, 10, 5, 3, 2, 13, 24, 1, -9]
print(f"První záporné číslo v seznamu: {prvni_vetsi_nez(seznam, prah)}")