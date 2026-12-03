#DEKORATORY, univerzalni sablona | pouziva se s @ pred definici jiny funkce
from random import randint

"""
import functools

def muj_dekorator(funkce):  
    @functools.wraps(funkce) # 1. Zachová metadata (jméno, dokumentaci)  
    def wrapper(*args, **kwargs): # 2. Přijme jakékoliv argumenty  
        # --- Kód PŘED ---  
        print(f"Log: Volám {funkce.__name__}")  
          
        # 3. Spustí původní funkci s jejími argumenty  
        vysledek = funkce(*args, **kwargs)  
          
        # --- Kód PO ---  
        print("Log: Dokončeno")  
          
        # 4. Vrátí výsledek původní funkce  
        return vysledek  
          
    return wrapper


"""

"""
#dekorator na čas
import time
from random import randint


def zmer_cas(funkce):  
    @functools.wraps(funkce) # 1. Zachová metadata (jméno, dokumentaci)  
    def wrapper(*args, **kwargs): # 2. Přijme jakékoliv argumenty  
        # --- Kód PŘED ---  
        pred = time.time()  
          
        # 3. Spustí původní funkci s jejími argumenty  
        funkce(*args, **kwargs)  
          
        # --- Kód PO ---  
        po = time.time()
          
        # 4. Vrátí výsledek původní funkce  
        return (po-pred) 
          
    return wrapper

    
#pak akorát dej před funkci
@zmer_cas
def serad()->list:
    cisla= [randint(0,10000)for i in range(5000)]

    for i in range(1,len(cisla)):
            akt = cisla[i]
            j = i-1
            while j >= 0 and akt < cisla[j] :
                    cisla[j + 1] = cisla[j]
                    j -= 1
            cisla[j + 1] = akt
    
    return cisla

@zmer_cas
def dlouhy():
     time.sleep(1)


if __name__ == "__main__":
    print(serad()) #vytiskne časy

    print(dlouhy())
"""