def posledni_vyskyt_index(seznam, hledany):
    i = 0
    posledni_index = -1
    while i < len(seznam):
        if hledany == seznam[i]:
            posledni_index = i
        i += 1
    return posledni_index


hledany = 5
seznam = [2, -4, 10, 5, 3, 5, 13, 24, 1, 6]
print(f"Poslední: {posledni_vyskyt_index(seznam, hledany)}")