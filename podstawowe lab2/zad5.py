# Zad. 5 - praca z plikiem notowania_gieldowe.txt

# a) Odczytanie pliku i wydrukowanie każdej linii
print("a) Zawartość pliku:")
with open("notowania_gieldowe.txt", "r") as plik:
    for linia in plik:
        print(linia)

# b) Dopisanie nowej spółki w kolejnej linii (tryb "a" - append)
#    "\n" przenosi ALR do nowej linii, bo ostatnia linia pliku nie kończy się enterem
with open("notowania_gieldowe.txt", "a") as plik:
    plik.write("\nALR, 113")

print("b) Zawartość pliku po dopisaniu:")
with open("notowania_gieldowe.txt", "r") as plik:
    for linia in plik:
        print(linia)
