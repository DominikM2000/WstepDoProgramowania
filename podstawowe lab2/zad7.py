# Zad. 7 - sprawdzenie poprawności hasła

Hasło = 'pk47!jy0893'

# Hasło musi mieć dokładnie 11 znaków ORAZ zawierać znak '!'
if len(Hasło) == 11 and '!' in Hasło:
    print("Hasło jest poprawne")
else:
    print("Hasło jest nie poprawne")
