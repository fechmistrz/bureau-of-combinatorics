# Twierdzenie o liczbach pięciokątnych

**Twierdzenie Eulera o liczbach pięciokątnych** mówi, o ile liczba $Q_0(n)$ [[partycje|partycji]] $n$ na parzystą liczbę różnych składników różni się od liczby $Q_1(n)$ partycji na nieparzystą ich liczbę^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], twierdzenie 10.9, s. 389 ]:
$$
Q_0(n) - Q_1(n) = \begin{cases} (-1)^k, & n = k(3k \pm 1)/2, \\ 0 & \text{w przeciwnym razie.} \end{cases}
$$
Liczby $k(3k-1)/2$ to liczby pięciokątne.
Razem z liczbami $k(3k+1)/2$ tworzą ciąg 0, 1, 2, 5, 7, 12, 15, 22, 26, …

Dla $n = 5$ partycje na różne składniki to $41$, $32$ i $5$, więc różnica wynosi $2 - 1 = 1$.
Dla $n = 6$ są to $51$, $42$, $6$ i $321$, więc różnica wynosi $2 - 2 = 0$.

Dowód jest kombinatoryczny: przekształcenie diagramów [[diagramy-ferrersa|Ferrersa]], które zmienia liczbę składników o jeden i zawodzi tylko dla liczb powyższej postaci.
Charalambides opisuje je na s. 389–391, z rysunkami 10.4–10.7^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 389–391 ].
Dowód ten pochodzi od [[fabian-franklin|Franklina]]^[ [[franklin1881|Franklin (1881)]] ].

%% TODO: brakuje notatki w zrodla/ dla franklin1881 i w osoby/ dla fabian-franklin. %%

## Tożsamość Eulera

Różnica $Q_0(n) - Q_1(n)$ to współczynnik przy $t^n$ w iloczynie $\prod_{i \ge 1} (1-t^i)$ (patrz [[partycje-z-ograniczeniami#Parzysta i nieparzysta liczba składników|parzysta i nieparzysta liczba składników]]), więc twierdzenie można zapisać jako
$$
\begin{aligned}
\prod_{i=1}^\infty (1-t^i) &= 1 + \sum_{k=1}^\infty (-1)^k \left( t^{k(3k-1)/2} + t^{k(3k+1)/2} \right) \\
&= 1 - t - t^2 + t^5 + t^7 - t^{12} - t^{15} + \ldots
\end{aligned}
$$
To wniosek 10.5^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 393–394 ], jedna z [[tozsamosci-partycji|tożsamości związanych z partycjami]].

## Rekurencja dla liczby partycji

Iloczyn $\prod_{i \ge 1} (1-t^i)$ jest odwrotnością funkcji tworzącej liczb $p(n)$.
Porównanie współczynników daje więc dla $n \ge 1$
$$
p(n) = \sum_{k \ge 1} (-1)^{k-1} \left[ p\left(n - \tfrac{k(3k-1)}{2}\right) + p\left(n - \tfrac{k(3k+1)}{2}\right) \right],
$$
gdzie $p(0) = 1$, a $p(m) = 0$ dla $m < 0$.
Początek tej sumy to
$$
p(n) = p(n-1) + p(n-2) - p(n-5) - p(n-7) + \ldots
$$
Na przykład $p(7) = p(6) + p(5) - p(2) - p(0) = 11 + 7 - 2 - 1 = 15$.
Dowód: wniosek 10.6^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 394 ].

%% Sprawdzone numerycznie dla n ≤ 40: różnica Q_0 − Q_1, współczynniki iloczynu, rekurencja dla p(n) i przykłady dla n = 5, 6, 7. %%

%% TODO: liczby pięciokątne u Aignera, s. 128. %%
