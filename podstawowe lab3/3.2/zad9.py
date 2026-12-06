# Zad. 9 - lista zakupów jako słownik (kwota)

zakupy = {
    "chleb": 4.50,
    "mleko": 3.20,
    "masło": 7.99,
    "jajka": 12.00,
    "ser": 9.49,
}

print("Lista zakupów:")
for artykul, kwota in zakupy.items():
    print("-", artykul, ":", kwota, "zł")

suma = sum(zakupy.values())
print("Łączne wydatki:", round(suma, 2), "zł")
