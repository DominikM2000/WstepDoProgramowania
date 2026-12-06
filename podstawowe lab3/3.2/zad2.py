# Zad. 2 - lista z imionami

imiona = ["Kasia", "Tomek", "Ania", "Marek"]

imiona.sort()
print("a) Posortowana lista:", imiona)

imiona.append("Zosia")
imiona.append("Bartek")
print("b) Po dodaniu dwóch osób:", imiona)
ostatnia = imiona.pop()
print("   pop() pobrał:", ostatnia, "| lista:", imiona)

imiona.insert(2, "Piotr")
print("c) Po wstawieniu na pozycję 3:", imiona)

imiona.reverse()
print("d) Odwrócona lista:", imiona)
imiona = imiona * 2
print("   Zdublowana lista:", imiona)
