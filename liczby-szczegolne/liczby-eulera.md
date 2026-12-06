# Liczby Eulera

**Liczba Eulera** $\left\langle {n \atop k} \right\rangle$ to liczba permutacji $\pi_1\pi_2\dots\pi_n$ zbioru $n$-elementowego, które mają $k$ wzniesień ($\pi_j < \pi_{j+1}$).

## Zależność rekurencyjna

Pokazać, że liczby Eulera spełniają zależność rekurencyjną
$$
\left\langle {n \atop k} \right\rangle = (k+1) \left\langle {n-1 \atop k} \right\rangle + (n-k) \left\langle {n-1 \atop k-1} \right\rangle
$$
dla całkowitych $n > 0$, z warunkami brzegowymi: $\left\langle {0 \atop k} \right\rangle = [k=0]$, $\left\langle {n \atop k} \right\rangle = 0$ dla $k < 0$.

Aigner^[ [[aigner2007|Aigner, A course in enumeration]], s. 30 ] poświęca im jedno zadanie.

## Tożsamość Worpitzky'ego

Liczby te mają być ciekawe, bo wiążą zwykłe potęgi ze współczynnikami dwumianowymi, jak orzeka **tożsamość Worpitzky'ego**.
Pokazać, że dla całkowitych $n > 0$ zachodzi
$$
x^n = \sum_k \left\langle {n \atop k} \right\rangle {x+k \choose n}.
$$

Rozwiązanie. Patrz praca Juliusa Worpitzky'ego^[ [[worpitzky1883|Worpitzky (1883)]] ].

%% Etykieta w LaTeXu: worpitzky_identity. Rekurencja i tożsamość Worpitzky'ego sprawdzone numerycznie (liczby Eulera policzone zliczaniem permutacji dla n ≤ 7). Wzór Schlömilcha – TODO w LaTeXu: Charalambides, strona 277 (patrz też notatka o liczbach Stirlinga). %%
%% TODO (źródła): brakuje notatki w zrodla/ i wpisu w bibliografia.bib dla klucza worpitzky1883. %%
