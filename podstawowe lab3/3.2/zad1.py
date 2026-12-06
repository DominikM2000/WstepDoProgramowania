# Zad. 1 - test operacji na listach

Moja_lista = [1, 17, 3, 5, 3, 4, 86, 90, 2, 21]
print("Lista:", Moja_lista)

print("lista[0]:", Moja_lista[0])
print("lista[-1]:", Moja_lista[-1])

print("len:", len(Moja_lista))
print("max:", max(Moja_lista))
print("min:", min(Moja_lista))
print("sum:", sum(Moja_lista))
print("sorted:", sorted(Moja_lista))
print("Lista po sorted (bez zmian):", Moja_lista)

Moja_lista.append(6)
print("append(6):", Moja_lista)

Moja_lista.insert(2, 5)
print("insert(2, 5):", Moja_lista)

ostatni = Moja_lista.pop()
print("pop() zwrócił:", ostatni, "| lista:", Moja_lista)

Moja_lista.reverse()
print("reverse():", Moja_lista)
Moja_lista.reverse()

Moja_lista.remove(3)
print("remove(3):", Moja_lista)

Moja_lista.extend([100, 200])
print("extend([100, 200]):", Moja_lista)

Moja_lista.sort()
print("sort():", Moja_lista)

lista2 = [7, 8, 9]
listaL = Moja_lista + lista2
listaM = lista2 * 5
print("lista + lista2:", listaL)
print("lista2 * 5:", listaM)

print("listaL[:3]:", listaL[:3])
print("listaL[5:]:", listaL[5:])
print("listaL[1:8:2]:", listaL[1:8:2])
print("listaL[::-1]:", listaL[::-1])

Moja_lista.clear()
print("clear():", Moja_lista)
