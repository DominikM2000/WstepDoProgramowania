# Zad. 9 - wczytywanie i przetwarzanie łańcuchów

imie = input("Podaj imię: ")
print("Witaj", imie)

wiek = input("Podaj wiek: ")
print("Twój wiek to:", wiek)

imie2 = input("Podaj imię: ")
nazwisko = input("Podaj nazwisko: ")
print("Inicjały:", imie2[0].upper() + "." + nazwisko[0].upper() + ".")

lancuch = input("Podaj łańcuch: ")
print(lancuch * 5)

lancuch1 = input("Podaj pierwszy łańcuch: ")
lancuch2 = input("Podaj drugi łańcuch: ")
lancuch3 = lancuch1 + lancuch2
print("Połączone łańcuchy:", lancuch3)

lancuch1 = input("Podaj pierwszy łańcuch: ")
lancuch2 = input("Podaj drugi łańcuch: ")
lancuch3 = lancuch1[:len(lancuch1) // 2] + lancuch2[len(lancuch2) // 2:]
print("Pierwsza połowa pierwszego + druga połowa drugiego:", lancuch3)
