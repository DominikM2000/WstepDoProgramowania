# Zad. 2 - porządkowanie trzech liczb od najmniejszej do największej
# bez użycia wbudowanych funkcji

x = int(input("Podaj x: "))
y = int(input("Podaj y: "))
z = int(input("Podaj z: "))

# Krok 1: jeśli x > y, zamieniamy je miejscami 
if x > y:
    tmp = x
    x = y
    y = tmp

# Krok 2: jeśli y > z, zamieniamy je - największa liczba trafia do z
if y > z:
    tmp = y
    y = z
    z = tmp

# Krok 3: po kroku 2 trzeba jeszcze raz porównać x i y
if x > y:
    tmp = x
    x = y
    y = tmp

print("Liczby uporządkowane rosnąco:", x, y, z)
