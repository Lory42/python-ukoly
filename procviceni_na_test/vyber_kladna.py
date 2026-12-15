def vyber_kladna(seznam):
    i = 0
    kladna = []
    while i < len(seznam):
        if seznam[i] > 0:
            kladna.append(seznam[i])
        i += 1
    return kladna




seznam = [2, -4, 10, 5, 3, 2, 13, 24, 1, -9]
print(f"Nový seznam: {vyber_kladna(seznam)}")