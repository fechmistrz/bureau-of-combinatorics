# Partycje na zadaną liczbę składników

**Partycja na $k$ składników** to taka [[partycje|partycja]], która ma dokładnie $k$ składników.
Liczbę partycji $n$ na $k$ składników oznacza się $p(n, k)$, a liczbę partycji $n$ na co najwyżej $k$ składników $P(n, k)$.
Zebrane tu rekurencje i funkcje tworzące pochodzą z podrozdziału 10.2 u Charalambidesa^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 370–376 ].

## Dwa opisy partycji

Kolejność składników nie gra roli, więc można je ustawić nierosnąco: partycja $n$ na $k$ składników to rozwiązanie równania
$$
x_1 + x_2 + \ldots + x_k = n, \qquad x_1 \ge x_2 \ge \ldots \ge x_k \ge 1.
$$
Tę samą partycję można opisać liczbami $y_i \ge 0$ mówiącymi, ile składników jest równych $i$:
$$
\begin{aligned}
y_1 + 2y_2 + \ldots + n y_n &= n, \\
y_1 + y_2 + \ldots + y_n &= k.
\end{aligned}
$$

## Podstawowe związki

Dla $n \ge 1$ zachodzi
$$
p(n) = \sum_{k=1}^n p(n, k), \qquad P(n, k) = \sum_{r=1}^k p(n, r),
$$
a ponadto $p(n, k) = P(n, k) - P(n, k-1)$ oraz $P(n, k) = p(n)$ dla $k \ge n$.
Po odjęciu jedynki od każdego z $k$ składników zostaje partycja liczby $n-k$ na co najwyżej $k$ składników, więc $p(n, k) = P(n-k, k)$, czyli $P(n, k) = p(n+k, k)$^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], twierdzenie 10.5, s. 384 ].
Liczba $P(n, k)$ zlicza zarazem partycje $n$ na składniki nie większe niż $k$ (patrz [[partycje-z-ograniczeniami|partycje z ograniczeniami]]), a $p(n, k)$ partycje $n$, których największy składnik to $k$ (patrz [[diagramy-ferrersa|diagramy Ferrersa]]).

## Rekurencje

Dla $2 \le k \le n-1$ zachodzi
$$
p(n, k) = \sum_{r=1}^{\min(k, n-k)} p(n-k, r),
$$
z warunkami początkowymi $p(n, 1) = p(n, n) = 1$ oraz $p(n, k) = 0$ dla $k > n$.
Dowód: twierdzenie 10.1 u Charalambidesa^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 371–372 ].

Wynikają stąd dwa wygodne wzory^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], uwaga 10.2, s. 372–373 ].
Dla $n/2 \le k \le n$ jest $p(n, k) = p(n-k)$, gdzie $p(0) = 1$.
Dla $1 \le k \le n$ jest natomiast
$$
p(n, k) = p(n-1, k-1) + p(n-k, k),
$$
gdzie $p(0, 0) = 1$ oraz $p(n, 0) = 0$ dla $n \ge 1$.
Charalambides wyprowadza ten drugi wzór dla $k < n/2$, a dowód niezależny od twierdzenia 10.1 zostawia jako ćwiczenie 1.

Dla liczb $P(n, k)$ rekurencja jest krótsza^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], wniosek 10.1, s. 373 ]:
$$
P(n, k) = P(n, k-1) + P(n-k, k),
$$
z warunkami początkowymi $P(n, 1) = 1$ oraz $P(0, k) = 1$.
Charalambides podaje ją dla $2 \le k \le n-1$ (w ćwiczeniu 2 dla $2 \le k \le n$), co nie wystarcza na przykład do wyliczenia $P(2, 3)$; można ją jednak stosować dla wszystkich $n \ge 1$ i $k \ge 2$, przyjmując $P(m, k) = 0$ dla $m < 0$.

## Ograniczenia z dwóch stron

Między liczbami partycji i [[kompozycje|kompozycji]] na $k$ składników zachodzą nierówności (ćwiczenie 20^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 402 ])
$$
k! \, q(n, k) \le {n-1 \choose k-1} \le k! \, p(n, k),
$$
gdzie $q(n, k)$ liczy [[partycje-z-ograniczeniami|partycje na różne składniki]]: składniki takiej partycji można poprzestawiać na $k!$ sposobów, a zwykłej partycji na co najwyżej tyle.
Ponieważ $q(n, k) = p(n - {k \choose 2}, k)$, to również
$$
k! \, p(n, k) \le {n + {k \choose 2} - 1 \choose k-1}.
$$
Oba ograniczenia na $p(n, k)$ są dla dużych $n$ asymptotycznie równe, więc przy ustalonym $k$
$$
p(n, k) \sim \frac{n^{k-1}}{k! \, (k-1)!}.
$$

## Małe wartości

Wartości $p(n, k)$ (w kolumnach $k$) i $p(n)$ dla $n \le 8$:

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | $p(n)$ |
|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 1 | 1 |  |  |  |  |  |  |  | 1 |
| 2 | 1 | 1 |  |  |  |  |  |  | 2 |
| 3 | 1 | 1 | 1 |  |  |  |  |  | 3 |
| 4 | 1 | 2 | 1 | 1 |  |  |  |  | 5 |
| 5 | 1 | 2 | 2 | 1 | 1 |  |  |  | 7 |
| 6 | 1 | 3 | 3 | 2 | 1 | 1 |  |  | 11 |
| 7 | 1 | 3 | 4 | 3 | 2 | 1 | 1 |  | 15 |
| 8 | 1 | 4 | 5 | 5 | 3 | 2 | 1 | 1 | 22 |

Liczby $P(n, k)$ to sumy częściowe wierszy.
Obie tablice dla $n \le 10$ są u Charalambidesa^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], tablice 10.1 i 10.2, s. 372–373 ].

## Funkcje tworzące

Funkcja tworząca dwóch zmiennych, przy $p(0, 0) = 1$, to
$$
G(t, u) = \sum_{n=0}^\infty \sum_{k=0}^n p(n, k) u^k t^n = \prod_{i=1}^\infty \frac{1}{1-ut^i},
$$
a dla ustalonego $k$
$$
G_k(t) = \sum_{n=k}^\infty p(n, k) t^n = t^k \prod_{i=1}^k \frac{1}{1-t^i}.
$$
Dowód: twierdzenie 10.2^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 374–375 ].
Podstawienie $u = 1$ do $G(t, u)$ daje [[partycje#Funkcja tworząca|funkcję tworzącą liczb wszystkich partycji]] (wniosek 10.2).

Dla liczb $P(n, k)$ odpowiednie wzory to
$$
F(t, u) = \sum_{n=0}^\infty \sum_{k=0}^\infty P(n, k) u^k t^n = \prod_{i=0}^\infty \frac{1}{1-ut^i}
$$
oraz
$$
F_k(t) = \sum_{n=0}^\infty P(n, k) t^n = \prod_{i=1}^k \frac{1}{1-t^i}.
$$
Dowód: wniosek 10.3^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 375–376 ].

Wszystkie te wzory to szczególne przypadki [[partycje-z-ograniczeniami|uniwersalnej funkcji tworzącej]].

%% Sprawdzone numerycznie dla n ≤ 30: związki podstawowe, obie rekurencje i wzory z uwagi 10.2, obie tablice z książki (n ≤ 10) oraz cztery funkcje tworzące. We wniosku 10.1 zakres 2 ≤ k ≤ n−1 razem z podanymi warunkami początkowymi nie pozwala wyliczyć wszystkich wartości (np. P(2, 3)); w ćwiczeniu 2 zakres jest już szerszy, 2 ≤ k ≤ n. %%

%% Ćwiczenie 20 (s. 402): wydrukowane ograniczenie k! p(n, k) ≤ C(n − r − 1, k − 1), r = k(k−1)/2, jest fałszywe (np. n = k = 2); poprawnie jest C(n + r − 1, k − 1). Asymptotyka p(n, k) to własny wniosek z obu ograniczeń. Sprawdzone numerycznie dla n ≤ 22. %%
