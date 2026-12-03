"""
#jednoradkovy if
#hodnota_pokud_pravda if podminka else hodnota_pokud_nepravda

vek = 20
stav = "dospely" if vek >= 18 else "nezletily"


# generování seznamů: [výraz for polozka in kolekce if podminka]
# Klasicky:
cisla = []
for x in range(5):
    cisla.append(x * 2)

# List Comprehension:
cisla = [x * 2 for x in range(5)]
"""

#pathlib knihovna na import souboru

"""
from pathlib import Path

path = Path(__file__).parent / "data.txt"

"""

#Vyjímky
"""
#základní syntax

try:  
    # Kód, který může vyvolat chybu  
    vysledek = 10 / 0  
except ZeroDivisionError:  
    # Kód, který se provede, pokud nastane dělení nulou  
    print("Nelze dělit nulou!")  
except Exception as e:  
    # Zachytí jakoukoliv jinou chybu  
    print(f"Jiná chyba: {e}")




#vlastní vyjímka
class HraSkoncilaError(Exception):  
    pass

# Použití  
raise HraSkoncilaError("Došly životy")

"""