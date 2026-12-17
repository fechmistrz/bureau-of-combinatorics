# Tożsamości związane z partycjami

**q-tożsamość** to tożsamość łącząca nieskończone iloczyny i szeregi w zmiennej $q$, często z drugą zmienną $x$.
Wiele z nich wynika z funkcji tworzących [[partycje|partycji]]; to temat podrozdziału 10.5 u Charalambidesa^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 391–395 ].

Punktem wyjścia jest rozwinięcie [[partycje-z-ograniczeniami|uniwersalnej funkcji tworzącej]] według potęg drugiej zmiennej:
$$
G(t, u; A) = \sum_{k=0}^\infty G_k(t; A) u^k, \qquad G_k(t; A) = \sum_{n=k}^\infty p(n, k; A) t^n.
$$
W literaturze zamiast $t$ i $u$ pisze się zwykle $q$ i $x$.

## Dwie typowe q-tożsamości

$$
\begin{aligned}
\prod_{i=1}^\infty \frac{1}{1-xq^i} &= \sum_{k=0}^\infty \frac{x^k q^k}{\prod_{j=1}^k (1-q^j)}, \\
\prod_{i=1}^\infty (1+xq^i) &= \sum_{k=0}^\infty \frac{x^k q^{k(k+1)/2}}{\prod_{j=1}^k (1-q^j)}.
\end{aligned}
$$
Pierwsza dotyczy wszystkich partycji, druga partycji na różne składniki; po prawej stronie partycje są pogrupowane według liczby składników $k$.
Dowód: twierdzenie 10.10^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 392 ].

## Tożsamość Gaussa-Jacobiego

Znana też jako potrójny iloczyn Jacobiego:
$$
\begin{aligned}
&\prod_{i=1}^\infty (1-q^{2i}) (1+xq^{2i-1}) (1+x^{-1}q^{2i-1}) \\
&\qquad = \sum_{k=-\infty}^\infty x^k q^{k^2}.
\end{aligned}
$$
Dla $x = 1$ po prawej stronie stoi $1 + 2q + 2q^4 + 2q^9 + \ldots$
Dowód korzysta z obu poprzednich tożsamości: twierdzenie 10.11^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 394–395 ].

Podstawienie $q^r$ w miejsce $q$ oraz $\pm q^s$ w miejsce $x$ daje całą rodzinę tożsamości (ćwiczenie 21^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 402 ]):
$$
\begin{aligned}
&\prod_{i=1}^\infty (1-q^{2ri}) (1 \pm q^{2ri-r+s}) (1 \pm q^{2ri-r-s}) \\
&\qquad = \sum_{k=-\infty}^\infty (\pm 1)^k q^{rk^2+sk}.
\end{aligned}
$$
Dla dolnych znaków oraz $r = 3/2$, $s = 1/2$ wychodzi stąd tożsamość Eulera z następnej sekcji.
Przejściem granicznym przy $r = 1/2$ dostaje się z kolei tożsamość Jacobiego dla sześcianu:
$$
\prod_{i=1}^\infty (1-q^i)^3 = \sum_{k=0}^\infty (-1)^k (2k+1) q^{k(k+1)/2}.
$$

## Tożsamość Eulera

Inny sposób polega na tym, żeby liczby $p(n; A)$ wyznaczyć niezależnie od ich funkcji tworzącej.
Tak z [[twierdzenie-o-liczbach-pieciokatnych#Tożsamość Eulera|twierdzenia o liczbach pięciokątnych]] powstaje rozwinięcie iloczynu $\prod_{i \ge 1} (1-q^i)$, nazywane tożsamością Eulera, a z niego [[twierdzenie-o-liczbach-pieciokatnych#Rekurencja dla liczby partycji|rekurencja dla liczby partycji]].

%% Sprawdzone numerycznie do stopnia 40: twierdzenia 10.10 i 10.11 oraz przypadek x = 1. Błędy w dowodach z książki (same twierdzenia są poprawne): na s. 392 we wzorze na G_k(t) brakuje czynnika t^k; na s. 395 w rozwinięciu iloczynu (1 − q^(2n+2j)) powinno być (−1)^r zamiast x^r, a w dwóch dalszych wzorach czynnik (−1)^r przed (−q/x)^r jest zbędny. %%

%% Ćwiczenie 21 (s. 402): w tożsamości Jacobiego w książce brakuje sześcianu po lewej stronie; z sześcianem sprawdzone numerycznie do stopnia 60. %%

%% TODO: potrójny iloczyn Jacobiego u Aignera. %%
