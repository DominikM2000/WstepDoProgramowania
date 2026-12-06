# Zad. 2 - 10 pierwszych liczb pierwszych (while + break)

liczba = 2
ile = 0
wynik = ""

while ile < 10:
    dzielnik = 2
    pierwsza = True
    while dzielnik < liczba:
        if liczba % dzielnik == 0:
            pierwsza = False
            break
        dzielnik += 1

    if pierwsza:
        if ile == 0:
            wynik = str(liczba)
        else:
            wynik = wynik + "," + str(liczba)
        ile += 1

    liczba += 1

print(wynik)
