# Funkce spočítá ciferný součt celkového čísla pomocí řetězce
# ***********************************************************
def cf(x):
    x_text = str(x)          # konvertuji integer na string
    soucet = 0
    i = 0
    while i < len(x_text):
        soucet += int(x_text[i])
        i += 1
    return soucet



# Hlavní program volá funkci
pocitadlo = 1
cislo = 0
while cislo >= 0:
    cislo = int(input(f"Zadej {pocitadlo}. číslo: "))
    pocitadlo += 1
    if cislo >= 0:
        print(f"Číslo {cislo} má ciferný součet {cf(cislo)}")
print("Konec programu")