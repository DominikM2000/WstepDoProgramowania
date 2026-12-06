# Zad. 1 - kontrola zużycia paliwa w samolocie (while)

paliwo = 100
paliwo_zużyte_na_s = 10
czas = 0

while paliwo > 0:
    print("Czas:", czas, "s - pozostało paliwa:", paliwo, "l")
    paliwo = paliwo - paliwo_zużyte_na_s
    czas = czas + 1
else:
    print("Koniec lotu.")
