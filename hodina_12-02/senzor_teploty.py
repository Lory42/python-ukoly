
def prumerna_hodnota(seznam):
    i = 0               # proměnná, která vybírá konkrétní prvek (index)
    pocet_teplot = len(seznam) # funkce len vrací počet prvků seznamu
    soucet = 0
    while i < pocet_teplot:    
        soucet += seznam[i]
        i += 1
    return soucet / pocet_teplot




teploty = [12.4, 10, 19.4, 20, 16.8, 18.8, 19]
print(f"Týdení průměrná teplota: {prumerna_hodnota(teploty)}")
print(f"Nejmenší teplota za týden: {prumerna_hodnota(teploty)}")