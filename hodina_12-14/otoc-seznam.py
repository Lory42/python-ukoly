def otoc_seznam(seznam):
    i = 0
    while i < len(seznam):
        posledni = seznam.pop()
        seznam.insert(i, posledni)
        i += 1
    return seznam










seznam = [1, 4, 6, 7, 2, 11, 13, 10]
print(f"Otočený seznam: {otoc_seznam(seznam)}")