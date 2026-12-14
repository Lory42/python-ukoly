def prvni_vetsi_nez(seznam, prah):
    i = 0
    while i < len(seznam):
        if prah > i:
            return seznam
        else:
            print(None)
    i += 1

prah = 8
seznam = [1, 4, 6, 7, 2, 11, 13, 10]
print(f"Větší číslo než práh: {prvni_vetsi_nez(seznam, prah)}")