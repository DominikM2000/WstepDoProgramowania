# Zad. 5 - pole i obwód prostokąta
# input() zawsze zwraca tekst, dlatego zamieniamy go na float
a = float(input("Podaj długość boku a: "))
b = float(input("Podaj długość boku b: "))

pole = a * b
obwod = 2 * a + 2 * b

print("Pole prostokąta:", pole)
print("Obwód prostokąta:", obwod)
