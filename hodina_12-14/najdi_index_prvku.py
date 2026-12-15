def najdi_index_prvku(seznam, hledany):
    i = 0
    while i < len(seznam):
        if seznam[i] == hledany:
            return i
        i += 1
    return -1

hledany = 10
seznam = [1, -4, 6, 7, -2, -11, -13, 10]
print(f"Hledané číslo má index: {najdi_index_prvku(seznam, hledany)}")