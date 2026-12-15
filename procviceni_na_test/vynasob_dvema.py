def vynasob_dvema(seznam):
    i = 0
    while i < len(seznam):
        seznam[i] *= 2
        i += 1
    return seznam


seznam = [2, -4, 10, 5, 3, 2, 13, 24, 1, -9]
print(f"Seznam s dvojísobekm: {vynasob_dvema(seznam)}")