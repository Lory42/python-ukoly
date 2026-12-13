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
    # 1. Ošetření neplatných vstupů
    if cislo < 0:
        return None
    
    # Podporované IT základy jsou 2, 8, 10 a 16
    if zaklad != 2 and zaklad != 8 and zaklad != 10 and zaklad != 16:
        return None
    
    # 2. Speciální případ pro nulu
    if cislo == 0:
        return "0"
    
    # 3. Samotný převod pomocí dělení se zbytkem
    vysledek = ""
    while cislo > 0:
        zbytek = cislo % zaklad
        cifra = cifra_na_znak(zbytek)
        vysledek = cifra + vysledek
        cislo = cislo // zaklad
        
    return vysledek


# ČÁST 2: Hlavní tělo programu

# Hlavička tabulky (tabulátor \t zarovná sloupce pod sebe)
print("DEC|          BIN|           OCT|            HEX")
print("----------------------------------------------------")

# Interval 0 až 16 krásně ukáže přechody přes všechny řády (2, 8 i 16)
i = 0
while i <= 16:
    dec_hodnota = preved_soustavu(i, 10)
    bin_hodnota = preved_soustavu(i, 2)
    oct_hodnota = preved_soustavu(i, 8)
    hex_hodnota = preved_soustavu(i, 16)
    
    print(dec_hodnota + "\t|\t" + bin_hodnota + "\t|\t" + oct_hodnota + "\t|\t" + hex_hodnota)
    i = i + 1

# Prázdný řádek a kontrola chybových stavů na závěr
print()
print("Test neplatného čísla:", preved_soustavu(-5, 2))
print("Test neplatného základu:", preved_soustavu(10, 5))