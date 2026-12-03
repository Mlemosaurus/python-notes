# Grafové algoritmy v Pythonu (BFS & Dijkstra)

## Reprezentace grafu v paměti
Nejefektivnější reprezentací pro řídké grafy (mapy, sítě, bludiště) je **seznam sousedů** pomocí slovníku (`dict`):

* **Neohodnocený graf:** `graf = {"A": ["B", "C"], "B": ["A"]}`
* **Ohodnocený graf:** `graf = {"A": [("B", 5), ("C", 2)], "B": [("A", 5)]}`

### Orientovaný vs. neorientovaný graf při načítání
* **Neorientovaný (obousměrný):** Přidáváš hranu `u -> v` i `v -> u`.
* **Orientovaný (jednosměrný):** Přidáváš jen `u -> v`, ale pro `v` musíš založit prázdný seznam (`graf.setdefault(v, [])`), aby u koncových uzlů nevznikla `KeyError`.

---

## Rychlé srovnání: Kdy co použít

| Vlastnost | BFS (Prohledávání do šířky) | Dijkstrův algoritmus |
| :--- | :--- | :--- |
| **Typ grafu** | Neohodnocený (všechny hrany mají cenu 1) | Ohodnocený (různé ceny/vzdálenosti hran) |
| **Omezení vah** | Bez vah | **Pouze nezáporné váhy** ($\ge 0$) |
| **Datová struktura** | Fronta (`collections.deque`) | Prioritní fronta / Min-Heap (`heapq`) |
| **Časová složitost** | $O(V + E)$ | $O((V + E) \log V)$ |
| **Typické použití** | Nejméně přestupů, tahy v hlavolamu, 2D bludiště | Navigace (km/čas), cena letenek, latence sítě |

*(Pozn.: $V$ = počet uzlů / vrcholů, $E$ = počet hran.)*

---

## Kritická pravidla při implementaci

### BFS
1. **Vždy používej `collections.deque`:** `popleft()` má složitost $O(1)$, zatímco `list.pop(0)` má $O(n)$.
2. **Zapisuj do `came_from` / `visited` ihned při vložení do fronty:** Nikdy nečekej až na vytažení z fronty, jinak se stejný uzel přidá do fronty vícekrát od různých sousedů.
3. **Prázdnost fronty testuj jako `while fronta:`** (nikdy `while fronta != []:`, protože `fronta` je objekt `deque`, ne `list`).

### Dijkstra
1. **Pořadí v n-tici pro `heapq`:** Vždy vkládej `(vzdalenost, uzel)`. Python řadí n-tice zleva doprava – kdyby byl první uzel, řadil by podle abecedy.
2. **Přeskakování zastaralých záznamů:** Protože `heapq` neumí snadno měnit priority prvků uvnitř haldy, vkládáme při zlepšení cesty novou dvojici. Při vytažení proto musíme zkontrolovat `if aktualni_cena > vzdalenosti[uzel]: continue`.
3. **Neměň `vzdalenosti[uzel]` uvnitř smyčky sousedů:** Novou cenu vždy počítej do pomocné proměnné `nova_cena = aktualni_cena + vaha`.