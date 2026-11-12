# Zad. 6 - wersja podstawowa
CENA_PALIWA = 6.5  # zł/l

droga = float(input("Podaj przejechaną drogę [km]: "))
spalanie = float(input("Podaj średnie spalanie [l/100 km]: "))

zuzycie = droga * spalanie / 100
koszt = zuzycie * CENA_PALIWA

print("Przewidywane zużycie paliwa:", round(zuzycie, 2), "l")
print("Szacowany koszt podróży:", round(koszt, 2), "zł")
