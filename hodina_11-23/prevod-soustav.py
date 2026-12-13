def cifra_na_znak(hodnota):
    if 0 <= hodnota <= 9:
        return str(hodnota)
    elif hodnota == 10:
        return "A"
    elif hodnota == 11:
        return "B"
    elif hodnota == 12:
        return "C"
    elif hodnota == 13:
        return "D"
    elif hodnota == 14:
        return "E"
    elif hodnota == 15:
        return "F"


def preved_soustavu(cislo, zaklad):

    if cislo < 0:
        return None
    

    if zaklad != 2 and zaklad != 8 and zaklad != 10 and zaklad != 16:
        return None
    

    if cislo == 0:
        return "0"
    

    vysledek = ""
    while cislo > 0:
        zbytek = cislo % zaklad
        cifra = cifra_na_znak(zbytek)
        vysledek = cifra + vysledek
        cislo = cislo // zaklad
        
    return vysledek


# ČÁST 2: Hlavní tělo programu


print("DEC|          BIN|           OCT|            HEX")
print("----------------------------------------------------")


i = 0
while i <= 16:
    dec_hodnota = preved_soustavu(i, 10)
    bin_hodnota = preved_soustavu(i, 2)
    oct_hodnota = preved_soustavu(i, 8)
    hex_hodnota = preved_soustavu(i, 16)
    
    print(dec_hodnota + "\t|\t" + bin_hodnota + "\t|\t" + oct_hodnota + "\t|\t" + hex_hodnota)
    i = i + 1


print()
print("Test neplatného čísla:", preved_soustavu(-5, 2))
print("Test neplatného základu:", preved_soustavu(10, 5))