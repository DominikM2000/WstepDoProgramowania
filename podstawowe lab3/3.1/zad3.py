# Zad. 3 - lista wszystkich adresów w dzielnicy (for)

ulice = ["Jagodowa", "Lipowa", "Kwiatowa", "Kasztanowa", "Polna"]

for ulica in ulice:
    for blok in range(1, 6):
        for lokal in range(1, 11):
            print("ul.", ulica, str(blok) + "/" + str(lokal))
