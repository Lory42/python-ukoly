def vynasob_dvema(seznam):
    i = 0
    while i < len(seznam):
        seznam[i] *= 2
        i += 1
    return seznam


seznam = [1, 4, 6, 7, 2, 11, 13, 10]
print(f"Nový seznam {vynasob_dvema(seznam)}")