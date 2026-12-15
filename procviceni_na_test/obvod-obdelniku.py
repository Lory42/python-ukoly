def spocitej_obdelnik(a, b):
    # Kontrola platnosti stran
    if a <= 0 or b <= 0:
        return None
    obvod = 2 * (a + b)
    return obvod  # vrátí obvod


# --- testování v hlavním programu ---
vysledek = spocitej_obdelnik(5, 3)

if vysledek is None:
    print("Neplatné rozměry obdélníku!")
else:
    obvod = vysledek
    print(f"Obdélník 5x3 -> Obvod: {obvod}")

# --- test neplatného vstupu ---
test_chyba = spocitej_obdelnik(-2, 4)
if test_chyba is None:
    print("Neplatné rozměry obdélníku (správně zachyceno).")