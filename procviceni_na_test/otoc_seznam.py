def otoc_seznam(seznam):
    i = 0
    while i < len(seznam):
        posledni = seznam.pop()
        seznam.insert(i, posledni)
        i += 1
    return seznam


seznam = [2, -4, 10, 5, 3, 5, 13, 24, 1, 6]
print(f"Otočený seznam: {otoc_seznam(seznam)}")