def pocet_pod_limitem(seznam, limit):
    i = 0
    pocet = 0
    while i < len(seznam):
        if limit > seznam[i]:
            pocet += 1
        i += 1
    return pocet

limit = 13
seznam = [2, -4, 10, 5, 3, 2, 13, 24, 1, -9]
print(f"Kolik indexů je pod limitem: {pocet_pod_limitem(seznam, limit)}")