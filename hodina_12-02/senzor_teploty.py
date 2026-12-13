
def prumerna_hodnota(seznam):
    i = 0               # proměnná, která vybírá konkrétní prvek (index)
    pocet_teplot = len(seznam) # funkce len vrací počet prvků seznamu
    soucet = 0
    while i < pocet_teplot:    
        soucet += seznam[i]
        i += 1
    return soucet / pocet_teplot

def nejmensi_namerena(seznam):
    i = 1
    pocet_teplot = len(seznam)
    nejmensi = seznam[0]
    while i < pocet_teplot:
        if seznam[i] < nejmensi:
            nejmensi = seznam[i]
        i += 1
    return nejmensi


def pocet_podprumernych(seznam):
    prumer = prumerna_hodnota(seznam)
    i = 0
    pocet_teplot = len(seznam)
    pocet = 0
    while i < pocet_teplot:
        if seznam[i] < prumer:
            pocet += 1
        i += 1
    return pocet



teploty = [12.4, 10, 19.4, 20, 16.8, 18.8, 19]


print(f"Týdenní průměrná teplota: {prumerna_hodnota(teploty)}")
print(f"Nejmenší teplota za týden: {nejmensi_namerena(teploty)}")
print(f"Počet dnů s podprůměrnou teplotou: {pocet_podprumernych(teploty)}")