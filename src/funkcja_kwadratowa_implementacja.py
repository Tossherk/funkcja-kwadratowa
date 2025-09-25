import math

def delta(a, b, c):
    return(math.pow(b,2) - 4 * a * c) 

def funkcja_kwadratowa(a, b, c):
    wynik = {
        "x0": None,
        "x1": None,
        "x2": None,
    }

    if a == 0:
        wynik["blad"] = "To nie jest funkcja kwadratowa."
    
    d = delta(a, b, c)
    wynik["delta"] = d
    
    if d > 0:
        x1 = (-b + math.sqrt(d)) / (2*a)
        x2 = (-b - math.sqrt(d)) / (2*a)
        
        wynik["x1"] = x1
        wynik["x2"] = x2
        
    elif d == 0:
        x0 = -b/(2*a)
        wynik["x0"] = x0
    else:
        wynik["brak_rozwiazan"] = True
        
    return wynik
    
def oblicz_pq (a, b, c):
    wynik = { }
    
    p = -b / (2 * a)
    wynik["p"] = p
    
    d = delta(a, b, c)
    q = -d / (4 * a)
    wynik["q"] = q
    
    return wynik
 
def postac_iloczynowa (a,b,c):  
    d = delta(a, b, c)
    miejsca_zerowe = funkcja_kwadratowa(a ,b, c)
    
    x1 = miejsca_zerowe["x1"]
    x2 = miejsca_zerowe["x2"]
    x0 = miejsca_zerowe["x0"]
    
    if d > 0:
        return f"{a}(x-{x1})*(x-{x2})"   
    elif d == 0:
        return f"{a}(x-{x0})^2"
    else:
        return "brak postaci iloczynowej"

def postac_kanoniczna (a,b,c):  
    p = oblicz_pq(a, b, c)["p"]
    q = oblicz_pq(a, b, c)["q"]
    
    return f"{a}(x-{p})^2 + {q}"