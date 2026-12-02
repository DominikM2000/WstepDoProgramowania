# Zad. 1 - wynik egzaminu na podstawie liczby punktów

punkty = int(input("Podaj liczbę zdobytych punktów: "))

if punkty > 80:
    print("Gratulacje! Zaliczyłeś egzamin w terminie 0.")
elif punkty >= 50:
    print("Twój wynik mieści się w przedziale 50-80 - możesz poprawić egzamin.")
else:
    print("Zdobyłeś poniżej 50 punktów - musisz poprawić egzamin.")
