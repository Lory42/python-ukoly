def vyber_kladna(seznam):
    i = 0
    kladna = []
    while i < len(seznam):
        if seznam[i] > 0:
            kladna.append(seznam[i])
        i += 1
    return kladna



seznam = [1, -4, 6, 7, -2, -11, -13, 10]
print(f"Nový seznam: {vyber_kladna(seznam)}")