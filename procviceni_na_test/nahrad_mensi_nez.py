def nahrad_mensi_nez(seznam, mez, nova_hodnota):
    i = 0
    while i < len(seznam):
         if seznam[i] < mez:
              seznam[i] = nova_hodnota
         i += 1
    return seznam


mez = 7
nova_hodnota = 5
seznam = [2, -4, 10, 5, 3, 2, 13, 24, 1, -9]
print(f"Nový seznam: {nahrad_mensi_nez(seznam, mez, nova_hodnota)}")