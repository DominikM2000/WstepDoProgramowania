# Zad. 6 - pętla nieskończona, wyjście po podaniu liczby ujemnej

while True:
    liczba = int(input("Podaj liczbę całkowitą (ujemna kończy program): "))
    if liczba < 0:
        print("Podano liczbę ujemną - koniec pętli.")
        break
    print("Podałeś liczbę:", liczba)
