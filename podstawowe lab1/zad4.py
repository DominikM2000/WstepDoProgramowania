# Zad. 4
Cena = 39.99
Rabat = 0.2

cena_po_rabacie = Cena * (1 - Rabat)

# :.2f -> liczba zmiennoprzecinkowa z 2 miejscami po przecinku
print(f"Cena przed rabatem: {Cena:.2f} PLN")
print(f"Rabat: {Rabat * 100:.0f}%")
print(f"Cena po rabacie: {cena_po_rabacie:.2f} PLN")
