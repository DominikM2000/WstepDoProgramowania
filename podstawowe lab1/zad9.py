# Zad. 9 - kalkulator
x = float(input("Podaj pierwszą liczbę: "))
y = float(input("Podaj drugą liczbę: "))

print(f"{x} + {y} = {x + y}")
print(f"{x} - {y} = {x - y}")
print(f"{x} * {y} = {x * y}")

if y != 0:
    print(f"{x} / {y} = {x / y}")
else:
    print("Dzielenie przez zero jest niemożliwe!")

print(f"{x} ** {y} = {x ** y}")
