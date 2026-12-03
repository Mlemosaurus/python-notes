from collections import deque
import heapq



# =====================================================================
# 1. NAČÍTÁNÍ GRAFU ZE SOUBORU
# =====================================================================
def nacti_graf(
    cesta: str,
    ohodnoceny: bool = True,
    orientovany: bool = False,
    oddelovac: str | None = None,
    preskocit_hlavicku: bool = False,
) -> dict:
    """
    Univerzální načítání grafu ze souboru.
    - oddelovac=None rozdělí řádek podle libovolného počtu mezer/tabulátorů.
    - Pro CSV soubory nastav oddelovac="," a preskocit_hlavicku=True.
    """
    graf = {}
    with open(cesta, "r", encoding="utf-8") as f:
        if preskocit_hlavicku:
            next(f, None)

        for radek in f:
            radek = radek.strip()
            if not radek or radek.startswith("#"):
                continue

            casti = radek.split(oddelovac)

            # UPRAV: Pokud má vstupní soubor jiný formát řádku, uprav rozbalení zde
            if ohodnoceny:
                u, v, vaha = casti[0], casti[1], int(casti[2])
                graf.setdefault(u, []).append((v, vaha)) #zkontroluje, jestli je vytvořen zápis s klíčem, přidá hodnoty setdefault(key, vychozi hodnota).append = přidej do hodnot
                if not orientovany:
                    graf.setdefault(v, []).append((u, vaha))
                else:
                    graf.setdefault(v, [])  # Ochrana proti KeyError u koncových uzlů
            else:
                u, v = casti[0], casti[1]
                graf.setdefault(u, []).append(v)
                if not orientovany:
                    graf.setdefault(v, []).append(u)
                else:
                    graf.setdefault(v, [])

    return graf


# =====================================================================
# 2. REKONSTRUKCE CESTY (společná pro BFS i Dijkstru)
# =====================================================================
def rekonstruuj_cestu(came_from: dict, start: str, cil: str) -> list[str]:
    """Vrátí seznam uzlů od 'start' do 'cil', nebo prázdný seznam, pokud cesta neexistuje."""
    if cil not in came_from:
        return []

    cesta = []
    aktualni = cil
    while aktualni is not None:
        cesta.append(aktualni)
        aktualni = came_from[aktualni]

    cesta.reverse()
    return cesta


# =====================================================================
# 3. BFS (Nejkratší cesta v neohodnoceném grafu)
# =====================================================================
def bfs(graf: dict, start: str, cil: str) -> list[str]:
    if start not in graf:
        return []

    fronta = deque([start])
    came_from = {start: None}  # Slouží zároveň jako množina navštívených uzlů

    while fronta:
        aktualni = fronta.popleft()

        # UPRAV: Pokud potřebuješ projít celý graf (nejen najít cíl), smaž tento blok
        if aktualni == cil:
            break

        # UPRAV: Pokud graf obsahuje dvojice (soused, vaha), změň na:
        # for soused, _ in graf[aktualni]:
        for soused in graf[aktualni]:
            if soused not in came_from:
                came_from[soused] = aktualni
                fronta.append(soused)

    return rekonstruuj_cestu(came_from, start, cil)


# =====================================================================
# 4. DIJKSTRA (Nejkratší cesta v ohodnoceném grafu s nezápornými vahami)
# =====================================================================
def dijkstra(graf: dict, start: str, cil: str) -> tuple[int | float, list[str]]:
    if start not in graf:
        return float("inf"), []

    vzdalenosti = {uzel: float("inf") for uzel in graf}
    vzdalenosti[start] = 0
    came_from = {start: None}
    pq = [(0, start)]  # Prioritní fronta: (aktualni_cena, uzel)

    while pq:
        aktualni_cena, aktualni = heapq.heappop(pq)

        # Přeskočení zastaralého záznamu v haldě
        if aktualni_cena > vzdalenosti[aktualni]:
            continue

        # UPRAV: Pokud chceš nejkratší vzdálenosti do VŠECH uzlů, smaž tento blok
        # a na konci vrať celý slovník 'vzdalenosti'
        if aktualni == cil:
            break

        for soused, vaha in graf[aktualni]:
            nova_cena = aktualni_cena + vaha
            if nova_cena < vzdalenosti[soused]:
                vzdalenosti[soused] = nova_cena
                came_from[soused] = aktualni
                heapq.heappush(pq, (nova_cena, soused))

    cesta = rekonstruuj_cestu(came_from, start, cil)
    return vzdalenosti.get(cil, float("inf")), cesta


# =====================================================================
# PŘÍKLAD RYCHLÉHO POUŽITÍ
# =====================================================================
if __name__ == "__main__":
    # Ukázka v paměti bez souboru
    ukazkovy_graf = {
        "A": [("B", 4), ("C", 2)],
        "B": [("A", 4), ("D", 5)],
        "C": [("A", 2), ("D", 1)],
        "D": [("B", 5), ("C", 1)],
    }

    cena, trasa = dijkstra(ukazkovy_graf, "A", "D")
    print(f"Dijkstra A -> D: cena = {cena}, trasa = {trasa}")