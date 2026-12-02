# Zad. 6 - sprawdzenie, czy wprowadzona litera jest duża czy mała

litera = input("Podaj literę: ")

if litera >= 'A' and litera <= 'Z':
    print("Litera", litera, "jest duża.")
elif litera >= 'a' and litera <= 'z':
    print("Litera", litera, "jest mała.")
else:
    print("To nie jest litera.")
