# Kompozycje

**Kompozycja** liczby naturalnej $n$ to przedstawienie jej jako sumy $x_1 + x_2 + \ldots + x_k$ dodatnich liczb naturalnych, w którym, inaczej niż w [[partycje|partycji]], kolejność składników gra rolę.
Poniższe wyniki to głównie treść ćwiczeń 16–19 u Charalambidesa^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 401–402 ].

## Ustalona liczba składników

Kompozycji $n$ na $k$ składników jest $c(n, k) = {n-1 \choose k-1}$ (patrz [[zliczanie-funkcji|kule i pudełka]]), więc wszystkich kompozycji $n$ jest $2^{n-1}$.
Funkcją tworzącą dwóch zmiennych jest
$$
\sum_{n=1}^\infty \sum_{k=1}^n c(n, k) u^k t^n = \frac{ut}{1-(1+u)t}.
$$

## Składniki z danego zbioru

Jeżeli składniki wolno brać tylko ze zbioru $S = \{s_1, s_2, \ldots\}$, to funkcją tworzącą liczb $c(n, k; S)$ kompozycji na $k$ składników, przy $c(0, 0; S) = 1$, jest
$$
\sum_{n=0}^\infty \sum_{k=0}^\infty c(n, k; S) u^k t^n = \frac{1}{1 - u \sum_{s \in S} t^s}.
$$

## Ograniczona wielkość składników

Kompozycji $n$ na składniki $1$ i $2$ jest $F_{n+1}$, gdzie $F_n$ to [[liczby-fibonacciego|liczby Fibonacciego]].

Niech ogólniej $c_r(n)$ oznacza liczbę kompozycji $n$ na składniki nie większe niż $r$.
Ich funkcja tworząca (przy $c_r(0) = 1$) to
$$
\sum_{n=0}^\infty c_r(n) t^n = \frac{1}{1-t-t^2-\ldots-t^r},
$$
stąd dla $n \ge r$ zachodzi rekurencja
$$
c_r(n) = c_r(n-1) + c_r(n-2) + \ldots + c_r(n-r),
$$
a dla $1 \le n < r$ ograniczenie niczego nie wyklucza i $c_r(n) = 2^{n-1}$.

Liczby te zliczają też ciągi zero-jedynkowe (albo wyniki rzutów monetą): słów długości $n$ nad alfabetem dwuliterowym, które nie zawierają $r$ jednakowych liter z rzędu, jest $2 c_{r-1}(n)$.
Długości kolejnych bloków jednakowych liter tworzą kompozycję $n$, a pierwszą literę można wybrać na dwa sposoby.

%% Ćwiczenie 19 (s. 401–402) definiuje Q_r(n) jako liczbę ciągów bez r jednakowych wyników z rzędu i twierdzi, że Q_r(n) = 2 c_r(n); poprawnie jest 2 c_(r−1)(n) (np. r = 2: są tylko dwa ciągi naprzemienne, a c_2(n) to liczby Fibonacciego). Ćwiczenie 18 używa numeracji f_n z funkcją tworzącą (1 − t − t^2)^(−1), więc f_n = F_(n+1). Sprawdzone numerycznie dla n ≤ 11, r ≤ 5. %%
