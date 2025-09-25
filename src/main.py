import os
from funkcja_kwadratowa_implementacja import *

os.system("cls") 

a = float(input("podaj a: "))
b = float(input("podaj b: "))
c = float(input("podaj c: "))

d = funkcja_kwadratowa(a, b, c)
pq = oblicz_pq(a, b, c)

print("Delta: ", d["delta"])
print("x0: ", d["x0"])
print("x1: ", d["x1"])
print("x2: ", d["x2"])

print("p: ",  pq["p"])
print("q: ",  pq["q"])

pi = postac_iloczynowa(a, b, c)
print("Postac iloczynowa: ", pi)

pk = postac_kanoniczna(a, b, c)
print("Postac kanoniczna: ", pk)