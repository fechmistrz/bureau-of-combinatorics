# Partycje z ograniczeniami na składniki

**Uniwersalna funkcja tworząca** to funkcja tworząca [[partycje|partycji]], w których dla każdego $i$ z góry ustalono, ile razy może wystąpić składnik $i$.
Obejmuje ona funkcje tworzące liczb $p(n)$, $p(n, k)$ i $P(n, k)$ z notatki o [[partycje-na-skladniki|partycjach na zadaną liczbę składników]] oraz wiele innych; to temat podrozdziału 10.3 u Charalambidesa^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 376–383 ].

## Twierdzenie ogólne

Niech $Y_1, Y_2, \ldots$ będą zbiorami nieujemnych liczb całkowitych, a $y_i$ liczbą składników równych $i$; dopuszcza się tylko partycje, w których $y_i \in Y_i$ dla każdego $i$.
Charalambides koduje te zbiory nieskończoną macierzą zerojedynkową $A = (a_{i,j})$, gdzie $i \ge 1$ i $j \ge 0$, w której $a_{i,j} = 1$ dokładnie wtedy, gdy $j \in Y_i$.
Liczby dopuszczalnych partycji oznacza się wtedy $p(n; A)$, $p(n, k; A)$ (na $k$ składników) i $P(n, k; A)$ (na co najwyżej $k$ składników).
Zachodzi
$$
\sum_{n=0}^\infty \sum_{k=0}^n p(n, k; A) u^k t^n = \prod_{i=1}^\infty \left( \sum_{j=0}^\infty a_{i,j} u^j t^{ij} \right).
$$
Czynnik o numerze $i$ odpowiada składnikowi $i$, a wskaźnik $j$ liczbie jego wystąpień.
Dowód: twierdzenie 10.3^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 377 ].

Podstawienie $u = 1$ daje funkcję tworzącą liczb $p(n; A)$, a pomnożenie prawej strony przez $(1-u)^{-1}$ funkcję tworzącą dwóch zmiennych liczb $P(n, k; A)$^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], wniosek 10.4, s. 377–378 ].
Jeżeli każdy zbiór $Y_i$ zawiera wszystkie nieujemne liczby całkowite, to dostaje się zwykłe liczby $p(n)$, $p(n, k)$ i $P(n, k)$.

Zamiast zer i jedynek można przypisać wystąpieniom składników dowolne wagi $u_i(k)$, gdzie $u_i(0) = 1$, z funkcjami $g_i(t) = \sum_{k \ge 0} u_i(k) t^k$.
Jeżeli $k_i$ oznacza liczbę składników równych $i$, to ważona suma po wszystkich partycjach $n$ iloczynów $u_1(k_1) u_2(k_2) \cdots u_n(k_n)$ jest współczynnikiem przy $t^n$ w iloczynie $\prod_{i \ge 1} g_i(t^i)$ (ćwiczenie 22^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 402–403 ]).

## Przypadki szczególne

Poniższe funkcje tworzące pochodzą z przykładów 10.2–10.4^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 378–381 ].
Indeks $0$ oznacza w nich składniki parzyste, a indeks $1$ nieparzyste.

| Partycje liczby $n$ | Warunek na $y_i$ | Funkcja tworząca |
|---|---|---|
| na różne składniki, $q(n)$ | $y_i \le 1$ | $\prod_{i \ge 1} (1 + t^i)$ |
| na składniki parzyste, $p_0(n)$ | $y_{2i-1} = 0$ | $\prod_{i \ge 1} (1 - t^{2i})^{-1}$ |
| na składniki nieparzyste, $p_1(n)$ | $y_{2i} = 0$ | $\prod_{i \ge 1} (1 - t^{2i-1})^{-1}$ |
| na różne składniki parzyste, $q_0(n)$ | $y_{2i} \le 1$, $y_{2i-1} = 0$ | $\prod_{i \ge 1} (1 + t^{2i})$ |
| na różne składniki nieparzyste, $q_1(n)$ | $y_{2i-1} \le 1$, $y_{2i} = 0$ | $\prod_{i \ge 1} (1 + t^{2i-1})$ |
| na składniki nie większe niż $k$, $R(n, k)$ | $y_i = 0$ dla $i > k$ | $\prod_{i=1}^k (1 - t^i)^{-1}$ |

Funkcje dwóch zmiennych, śledzące także liczbę składników, powstają przez zastąpienie w każdym czynniku potęgi $t^i$ iloczynem $u t^i$.
Równość $q(n) = p_1(n)$ to [[partycje#Twierdzenie Eulera i uogólnienia|twierdzenie Eulera]].

Ostatni wiersz tabeli zgadza się z funkcją tworzącą liczb $P(n, k)$, więc $R(n, k) = P(n, k)$: partycji na składniki nie większe niż $k$ jest tyle samo, co partycji na co najwyżej $k$ składników.

Niech jeszcze $q(n, k)$ oznacza liczbę partycji $n$ na $k$ różnych składników.
Dla ustalonego $k$ zachodzi^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], przykład 10.2, s. 378–379 ]
$$
\sum_{n=0}^\infty q(n, k) t^n = t^{k(k+1)/2} \prod_{j=1}^k \frac{1}{1-t^j}.
$$
Porównanie z funkcją tworzącą liczb $P(n, k)$ daje
$$
q(n, k) = P\left(n - \tfrac{k(k+1)}{2},\ k\right) = p\left(n - \tfrac{k(k-1)}{2},\ k\right),
$$
przy czym wszystkie trzy liczby są zerami dla $n < k(k+1)/2$.
To twierdzenie 10.6^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 385 ]; dowód kombinatoryczny podaje uwaga 10.3 (s. 385–386).

Dla $2 \le k \le n$ zachodzi ponadto rekurencja $q(n, k) = q(n-k, k) + q(n-k, k-1)$ (ćwiczenie 5^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 397 ]).
Podobne funkcje tworzące mają partycje na $k$ różnych składników parzystych albo nieparzystych (ćwiczenie 7, s. 398): jest to iloczyn $\prod_{i=1}^k (1-t^{2i})^{-1}$ pomnożony odpowiednio przez $t^{k(k+1)}$ albo przez $t^{k^2}$.
O partycjach na co najwyżej $k$ różnych składników traktuje ćwiczenie 6 (s. 397).

## Liczba i wielkość składników

Można ograniczyć jednocześnie liczbę i wielkość składników.
Dla składników nie większych niż $r$ wystarczy urwać iloczyn z uniwersalnej funkcji tworzącej na $i = r$, a potem odczytać współczynnik przy $u^k$^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], ćwiczenia 3, 8 i 13, s. 396–400 ].
Wychodzą wtedy następujące funkcje tworzące zmiennej $t$:

| Partycje na składniki nie większe niż $r$ | Funkcja tworząca |
|---|---|
| na co najwyżej $k$ składników | $\prod_{i=1}^r (1-t^{k+i}) (1-t^i)^{-1}$ |
| na dokładnie $k$ składników | $t^k \prod_{i=1}^k (1-t^{r+i-1}) (1-t^i)^{-1}$ |
| na $k \le r$ różnych składników | $t^{k(k+1)/2} \prod_{i=1}^k (1-t^{r-i+1}) (1-t^i)^{-1}$ |

Iloczyny te to [[q-analogi#q-współczynniki dwumianowe|q-współczynniki dwumianowe]] zmiennej $q = t$, na przykład pierwszy z nich to $\begin{bmatrix} k+r \\ r \end{bmatrix}_t$.

## Najmniejszy składnik

Niech $r(n, m)$ oznacza liczbę partycji $n$, których najmniejszy składnik jest równy $m$.
Wtedy $r(n, 1) = p(n-1)$, $r(n, n) = 1$ oraz
$$
r(n, m) = r(n-1, m-1) - r(n-m, m-1)
$$
dla $2 \le m \le \lfloor (n+1)/2 \rfloor$, a funkcja tworząca to
$$
\sum_{n=m}^\infty r(n, m) t^n = t^m \prod_{i=m}^\infty \frac{1}{1-t^i}
$$
(ćwiczenie 4^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 397 ]).

## Parzysta i nieparzysta liczba składników

Niech $P_0(n)$ i $P_1(n)$ oznaczają liczby partycji $n$ na parzystą i na nieparzystą liczbę składników, a $Q_0(n)$ i $Q_1(n)$ to samo dla partycji na różne składniki.
Ich funkcje tworzące powstają z funkcji dwóch zmiennych przez podstawienie $u = \pm 1$^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], przykład 10.5, s. 381–382 ]:
$$
\begin{aligned}
\sum_{n=0}^\infty P_0(n) t^n &= \frac{1}{2} \left( \prod_{i=1}^\infty \frac{1}{1-t^i} + \prod_{i=1}^\infty \frac{1}{1+t^i} \right), \\
\sum_{n=0}^\infty Q_0(n) t^n &= \frac{1}{2} \left( \prod_{i=1}^\infty (1+t^i) + \prod_{i=1}^\infty (1-t^i) \right).
\end{aligned}
$$
We wzorach dla $P_1(n)$ i $Q_1(n)$ drugi iloczyn występuje ze znakiem minus.
Stąd różnica $Q_0(n) - Q_1(n)$ jest współczynnikiem przy $t^n$ w iloczynie $\prod_{i \ge 1} (1 - t^i)$; opisuje go [[twierdzenie-o-liczbach-pieciokatnych|twierdzenie Eulera o liczbach pięciokątnych]].

## Wybrane składniki

Niech $D(n; i_1, \ldots, i_r)$ oznacza liczbę partycji $n$ na składniki ze zbioru $\{i_1, \ldots, i_r\}$.
Wtedy
$$
\sum_{n=0}^\infty D(n; i_1, \ldots, i_r) t^n = \prod_{s=1}^r \frac{1}{1-t^{i_s}}.
$$
Typowe zastosowanie to rozmienianie pieniędzy^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], przykład 10.6, s. 382–383 ]: na ile sposobów można wypłacić dolara monetami 5-, 10-, 25- i 50-centowymi, mając ich dowolnie wiele?
Po podzieleniu wszystkich kwot przez 5 szukaną liczbą jest $D(20; 1, 2, 5, 10)$, czyli współczynnik przy $t^{20}$ w rozwinięciu
$$
\frac{1}{(1-t)(1-t^2)(1-t^5)(1-t^{10})}.
$$
Sposobów jest 40.

%% Sprawdzone numerycznie dla n ≤ 24: twierdzenie 10.3 na losowych zbiorach Y_i, wszystkie wiersze tabeli, q(n) = p_1(n), R(n, k) = P(n, k), funkcja tworząca q(n, k) oraz wzory dla parzystej i nieparzystej liczby składników. Liczba 40 w zadaniu o monetach wyliczona (w książce jej nie ma). %%

%% Ćwiczenia 3–8, 13 i 22 sprawdzone numerycznie dla n ≤ 22. Błędy w książce: w ćwiczeniu 3 (s. 396–397) iloczyn dla F_r(t, u) powinien zaczynać się od i = 0 (brakuje czynnika (1 − u)^(−1)), a w F_(r,k)(t) zamiast (1 − t^(r+i)) powinno być (1 − t^(k+i)); w ćwiczeniu 4 w funkcji tworzącej stoi zbędne u; w ćwiczeniu 6 jest F_0(t) = 2 zamiast F_0(t) = 1; w ćwiczeniu 13 napisano p(n, k, r) tam, gdzie chodzi o q(n, k, r). %%
