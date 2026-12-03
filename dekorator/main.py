#DEKORATORY, univerzalni sablona | pouziva se s @ pred definici jiny funkce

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
def serad():
    pass
"""