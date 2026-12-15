def najdi_index_prvku(seznam, hledany):
    i = 0
    while i < len(seznam):
        if seznam[i] == hledany:
            return i
        i += 1
    return -1



hledany = -4
seznam = [2, -4, 10, 5, 3, 2, 13, 24, 1, -9]
print(f"Index, kde je hledané číslo: {najdi_index_prvku(seznam, hledany)}")