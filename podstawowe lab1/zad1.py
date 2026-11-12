# Zad. 1 A) Typy wyników działań i znaczenie operatorów

print("=== Zad. 1 A ===")
print(1 + 2, type(1 + 2))          # 3 <class 'int'>     + dodawanie; int + int = int
print(1 + 4.5, type(1 + 4.5))      # 5.5 <class 'float'> int + float = float
print(3 / 2, type(3 / 2))          # 1.5 <class 'float'> / dzielenie zmiennoprzecinkowe - ZAWSZE float
print(4 / 2, type(4 / 2))          # 2.0 <class 'float'> nawet gdy dzieli się bez reszty, wynik to float
print(3 // 2, type(3 // 2))        # 1 <class 'int'>     // dzielenie całkowite (zaokrągla w dół)
print(-3 // 2, type(-3 // 2))      # -2 <class 'int'>    // zaokrągla w dół, czyli w stronę minus nieskończoności: -1.5 -> -2
print(11 % 2, type(11 % 2))        # 1 <class 'int'>     % reszta z dzielenia (11 = 5*2 + 1)
print(2 ** 10, type(2 ** 10))      # 1024 <class 'int'>  ** potęgowanie
print(8 ** (1 / 3), type(8 ** (1 / 3)))  # 2.0 <class 'float'> potęga ułamkowa = pierwiastek (tu: sześcienny)

# Zad. 1 B) Konwersje typów
print("\n=== Zad. 1 B ===")
print(int(3.0), type(int(3.0)))        # 3      float -> int (obcina część ułamkową)
print(float(3), type(float(3)))        # 3.0    int -> float
print(float("3"), type(float("3")))    # 3.0    tekst -> float (tekst musi wyglądać jak liczba)
print(str(12.4), type(str(12.4)))      # '12.4' liczba -> tekst
print(bool(0), type(bool(0)))          # False  0 to fałsz, każda inna liczba to True
