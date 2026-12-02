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




















volba = input("Jaký obrazec chceš vykreslit?")
strana = int(input("Jak velká má být jeho strana?: "))
