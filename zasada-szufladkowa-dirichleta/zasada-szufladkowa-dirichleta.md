# Zasada szufladkowa Dirichleta

**Zasada szufladkowa Dirichleta** mówi, że jeśli $n+1$ obiektów rozmieści się w $n$ szufladach, to w co najmniej jednej szufladzie znajdą się co najmniej dwa obiekty.
Uogólnienie: jeśli $kn+1$ obiektów rozmieści się w $n$ szufladach, to w co najmniej jednej znajdzie się co najmniej $k+1$ obiektów.

Zasadę omawia Charalambides^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 38 ].
Chen i Koh poświęcają jej cały rozdział 3^[ [[chenkoh1992|Chen, Koh, Principles and techniques in combinatorics]], s. 119–144 ], w wersji $(k, n, kn+1)$.
Od niej przechodzą do liczb Ramseya^[ [[chenkoh1992|Chen, Koh, Principles and techniques in combinatorics]], s. 132–133 ]; na s. 133 jest nierówność $R(p, q) \le R(p-1, q) + R(p, q-1)$ (patrz [[teoria-ramseya|teoria Ramseya]]).

## Para liczb, z których jedna dzieli drugą

Niech $X \subseteq [2n]$ będzie zbiorem $n+1$ liczb.
Pokazać, że istnieją dwie liczby $x, y \in X$ takie, że jedna dzieli drugą.

## Blok o sumie podzielnej przez długość ciągu

Niech $x_1, x_2, \ldots, x_n$ będą liczbami całkowitymi.
Pokazać, że istnieją dwa indeksy $i \le j$ takie, że suma $x_{i} + x_{i+1} + \ldots + x_j$ jest podzielna przez $n$.

%% W LaTeXu zadania miały postać „Wtedy istnieją…” (twierdzenia bez „Pokazać, że”), a indeksy i, j bez warunku i ≤ j; dopisane. Przy drugim zadaniu w LaTeXu stał komentarz „ciąg dalszy” (miały być kolejne zadania). Sprawdzone: pierwsze zadanie zliczaniem dla n ≤ 10 (i jest ostre, bo zbiór {n+1, …, 2n} nie ma takiej pary), drugie dla wszystkich ciągów reszt modulo n dla n ≤ 7. %%
%% Uwagi z LaTeXu: „(k, n, kn+1)” przy rozdziale 3 Chena i Koha zinterpretowane jako wersja zasady z kn+1 obiektami w n szufladach; angielskie zdanie „The pigeonhole principle. Show that if n + 1 objects are distributed into n cells, then at least one cell contains at least two objects.” stało jako treść zasady. %%
