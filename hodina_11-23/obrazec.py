print("VÍTEJ V PROGRAMU PRO KRESLENÍ GEOMETRICKÝCH TVARŮ")

def ctverec(strana):
    radek = 0
    while radek < strana:
        print(" * " * strana)
        radek += 1

def ctverec_duty(strana):
    radek = 0
    while radek < strana:
        if radek == 0 or radek == strana -1:
            print(" * " * strana)
        else:
            print(" * " + "   " * (strana - 2) + " * ")
        radek += 1

def obdelnik(a, b):
    radek = 0
    while radek < b:
        print(" * " * a)
        radek += 1

def obdelnik_duty(a, b):
    radek = 0
    while radek < b:
        if radek == 0 or radek == b -1:
            print(" * " * a)
        else:
            print(" * " + "   " * (a - 2) + " * ")
        radek += 1

def trojuhelnik_pr_lev(vyska):
    radek = 0
    while radek <= vyska:
        print(" * " * radek)
        radek += 1

def trojuhelnik_pr_prv(vyska):
    radek = 1
    while radek <= vyska:
        mezery = "   " * (vyska - radek)
        hvezdicky = " * " * radek
        print(mezery + hvezdicky)
        radek += 1

def rovnor_trojuhelnik_lich(zakladna):
    hvezdicky = 1
    mezery = zakladna // 2

    while hvezdicky <= zakladna:
        print(" " * mezery + "*" * hvezdicky)
        hvezdicky += 2
        mezery -= 1

def rovnor_trojuhelnik_sudy(zakladna):
    hvezdicky = 2
    mezery = (zakladna // 2) - 1
    
    while hvezdicky <= zakladna:
        print(" " * mezery + "*" * hvezdicky)
        hvezdicky += 2
        mezery -= 1


pokracovat = "ano"

while pokracovat == "ano":
    volba = input("Jaký obrazec chceš vykreslit?: ")

    if volba == "c":
        strana = int(input("Jak velká má být jeho strana?: "))
        ctverec(strana)

    elif volba == "cn":
        strana = int(input("Jak velká má být jeho strana?: "))
        ctverec_duty(strana)

    elif volba == "o":
        a = int(input("Zadej šířku (a): "))
        b = int(input("Zadej výšku (b): "))
        obdelnik(a, b)

    elif volba == "on":
        a = int(input("Zadej šířku (a): "))
        b = int(input("Zadej výšku (b): "))
        obdelnik_duty(a, b)

    elif volba == "tpl":
        vyska = int(input("Zadej výšku trojúhelníku?: "))
        trojuhelnik_pr_lev(vyska)

    elif volba == "tpp":
        vyska = int(input("Zadej výšku trojúhelníku?: "))
        trojuhelnik_pr_prv(vyska)

    elif volba == "trl":
        zakladna = int(input("Zadej lichou délku základny?: "))
        rovnor_trojuhelnik_lich(zakladna)

    elif volba == "trs":
        zakladna = int(input("Zadej sudou délku základny?: "))
        rovnor_trojuhelnik_sudy(zakladna)

    pokracovat = input("Chceš vykreslit další obrazec?: ")

print("DĚKUJI ZA POUŽITÍ PROGRAMU")
