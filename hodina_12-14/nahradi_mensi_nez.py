def nahrad_mensi_nez(seznam, mez, nova_hodnota):
    i = 0
    while i < len(seznam):
        if mez > seznam[i]:
            seznam[i] = nova_hodnota
        i += 1
    return seznam




nova_hodnota = 4
mez = 6
seznam = [1, -4, 6, 7, -2, -11, -13, 10]
print(f"Nový seznam: {nahrad_mensi_nez(seznam, mez, nova_hodnota)}")