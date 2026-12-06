# Proste ciągi i ich funkcje tworzące

Poniższa lista powstała na podstawie Grahama, Knutha i Patashnika^[ [[grahamknuthpatashnik2011|Graham, Knuth, Patashnik, Matematyka konkretna]], s. 372 ].
W kolejnych kolumnach podano funkcję tworzącą, współczynnik przy $z^n$ oraz początek szeregu.

| Funkcja tworząca | Współczynnik przy $z^n$ | Początek szeregu |
| --- | --- | --- |
| $z^m$ | $[n = m]$ | $z^m$ |
| $\dfrac{1}{1-z}$ | $1$ | $1 + z + z^2 + z^3 + \ldots$ |
| $\dfrac{1}{1+z}$ | $(-1)^n$ | $1 - z + z^2 - z^3 + \ldots$ |
| $\dfrac{1}{1-\lambda z}$ | $\lambda^n$ | $1 + \lambda z + \lambda^2 z^2 + \lambda^3 z^3 + \ldots$ |
| $\dfrac{1}{1-z^m}$ | $[m \mid n]$ | $1 + z^m + z^{2m} + z^{3m} + \ldots$ |
| $(1+z)^m$ | ${m \choose n}$ | $1 + {m \choose 1} z + {m \choose 2} z^2 + {m \choose 3} z^3 + \ldots$ |
| $\dfrac{1}{(1-z)^{m+1}}$ | ${m+n \choose n}$ | $1 + {m+1 \choose 1} z + {m+2 \choose 2} z^2 + \ldots$ |
| $\log \dfrac{1}{1-z}$ | $\dfrac{1}{n}$ dla $n \ge 1$ | $z + \dfrac{1}{2} z^2 + \dfrac{1}{3} z^3 + \dfrac{1}{4} z^4 + \ldots$ |
| $\log (1+z)$ | $\dfrac{(-1)^{n+1}}{n}$ dla $n \ge 1$ | $z - \dfrac{1}{2} z^2 + \dfrac{1}{3} z^3 - \dfrac{1}{4} z^4 + \ldots$ |
| $e^z$ | $\dfrac{1}{n!}$ | $1 + z + \dfrac{1}{2} z^2 + \dfrac{1}{6} z^3 + \dfrac{1}{24} z^4 + \ldots$ |

%% W LaTeXu każdy wiersz miał komentarz z numerem wzoru w Matematyce konkretnej (s. 372: wzory 2, 3, 4, 12, 6, 10, 13, 14, 15, 16 z listy). Szereg dla log(1+z) kończył się w LaTeXu znakiem „− …” po wyrazie z^6, co nie zgadza się ze znakami kolejnych wyrazów; w tabeli skrócono do czterech wyrazów, a wiersze pierwotnie rozpisane do z^7 lub z^6 (1/(1+z), 1/(1-z^m), log) zapisano krócej. Lista w LaTeXu była zapisana w trzech kolumnach (alignat); tu tabela. Wszystkie wiersze sprawdzone numerycznie, w tym dla wymiernych wykładników m w (1+z)^m. %%

## Sumy częściowe

Mnożenie funkcji tworzących ma kilka szczególnych i interesujących przypadków.
Na przykład pomnożenie funkcji tworzącej przez $1/(1-z)$ daje funkcję tworzącą dla sum częściowych wyjściowego ciągu (patrz też Charalambides^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 194–196 ]):
$$
\frac{1}{1-z} \cdot A(z) = \sum_{n = 0}^\infty \left(\sum_{k=0}^n a_k \right) z^n.
$$
Na przykład
$$
\frac{1}{(1-z)^2} = \sum_{n = 0}^\infty (n+1) z^n.
$$

Z tą wiedzą można jeszcze raz zmierzyć się z przykładem z [[dzialania-na-funkcjach-tworzacych|działań na funkcjach tworzących]] (jak Wilf^[ [[wilf1994|Wilf (1994)]], s. 37 ]).

Znaleźć wzór na sumę kwadratów pierwszych $n$ liczb naturalnych, korzystając tym razem z funkcji tworzących.

Rozwiązanie. Funkcją tworzącą ciągu $1, 1, 1, \ldots$ jest $1/(1-x)$, więc funkcją tworzącą ciągu $n^2$ jest
$$
\left(x \frac{\mathrm{d}}{\mathrm{d}x} \right)^2 \frac{1}{1-x} = \frac{x(1+x)}{(1-x)^3}.
$$
Szukana suma to ciąg sum częściowych ciągu $n^2$, więc po przemnożeniu przez $1/(1-x)$ dostaje się
$$
\frac{x(1+x)}{(1-x)^4},
$$
a współczynnik przy $x^n$ jest sumą pierwszych $n$ kwadratów.
Ponieważ $[x^k] \dfrac{1}{(1-x)^4} = {k+3 \choose 3}$, szukana suma wynosi
$$
{n+2 \choose 3} + {n+1 \choose 3} = \frac{1}{6} n (n+1) (2n+1).
$$

Znaleźć funkcję tworzącą ciągu liczb harmonicznych $H_n = 1 + 1/2 + 1/3 + \ldots + 1/n$.

Rozwiązanie (od Wilfa^[ [[wilf1994|Wilf (1994)]], s. 38 ]). Liczby harmoniczne są ciągiem sum częściowych ciągu $a_n = 1/n$.
Pochodna funkcji tworzącej tego ciągu to
$$
\sum_{n=1}^\infty x^{n-1} = \frac{1}{1-x},
$$
więc sama funkcja jest równa $\int_0^x \frac{\mathrm{d}t}{1-t} = \log \frac{1}{1-x}$, zgodnie z tabelą powyżej.
Po pomnożeniu przez $1/(1-x)$ mamy
$$
\sum_{n=1}^\infty H_n x^n = \frac{1}{1-x} \log \frac{1}{1-x}.
$$
Jest to przypadek $m = 0$ pierwszego ze wzorów poniżej.

Niech $F_n$ oznacza ciąg Fibonacciego ($F_0 = 0$, $F_1 = 1$).
Pokazać, że $F_0 + F_1 + \ldots + F_n = F_{n+2} - 1$.

Funkcję tworzącą ciągu Fibonacciego wyznacza się w notatce [[rozwiazywanie-rekurencji-funkcjami-tworzacymi|Rozwiązywanie rekurencji funkcjami tworzącymi]].

%% Etykiety w LaTeXu: dfmvjdknvdfnvlkfdjngkubvi (suma kwadratów), dfjkvbdlgvderkfvder (liczby harmoniczne). W LaTeXu zadanie o sumie Fibonacciego nie miało rozwiązania ani etykiety i oznaczało ciąg małą literą f_n; tutaj F_n, jak w notatce o liczbach Fibonacciego. Rozwiązanie zadania o sumie kwadratów w LaTeXu używało N zamiast n w wyniku; ujednolicono. Rozwiązanie zadania o liczbach harmonicznych w LaTeXu pisało „pochodna ft tego ciągu to sum x^n = 1/(1-x)”, z pominięciem funkcji tworzącej samego ciągu 1/n; uzupełniono całkę i odwołanie do tabeli. Sprawdzone numerycznie: ft sum kwadratów x(1+x)/(1-x)^4, wzór C(n+2,3)+C(n+1,3) dla n < 12, ft liczb harmonicznych, F_0+…+F_n = F_{n+2}-1 (ft z/((1-z)(1-z-z^2))). %%

## Zestawienie z Matematyki konkretnej

Poniższe wzory pochodzą z książki Grahama, Knutha i Patashnika^[ [[grahamknuthpatashnik2011|Graham, Knuth, Patashnik, Matematyka konkretna]], s. 390 ], gdzie mają numery od (7.43) do (7.56).
Występują w nich liczby Stirlinga ${n \brace k}$ i ${n \brack k}$ (patrz [[liczby-stirlinga]]), liczby Eulera $\left\langle {n \atop k} \right\rangle$ (patrz [[liczby-eulera]]), liczby Bernoulliego $B_n$ i liczby Fibonacciego $F_n$ (patrz [[liczby-fibonacciego]]), liczby harmoniczne $H_n$ oraz potęgi kroczące (patrz [[potegi-kroczace]]).

Wzory (7.43)–(7.45): z liczbami harmonicznymi, Bernoulliego i Fibonacciego,
$$
\begin{aligned}
\frac{1}{(1-z)^{m+1}} \log \frac{1}{1-z} &= \sum_{n=0}^\infty (H_{m+n} - H_m) {m + n \choose n} \cdot z^n, \\
\frac{z}{e^z - 1} &= \sum_{n=0}^\infty B_n \cdot \frac{z^n}{n!}, \\
\frac{F_m z}{1-(F_{m-1} + F_{m+1})z + (-1)^m z^2} &= \sum_{n=0}^\infty F_{mn} \cdot z^n.
\end{aligned}
$$

Wzory (7.46)–(7.52): z liczbami Stirlinga,
$$
\begin{aligned}
\sum_{k} {m \brace k} \frac{k! \, z^k}{(1-z)^{k+1}} &= \sum_{n=0}^\infty n^m \cdot z^n, \\
(1/z)^{\overline{-m}} &= \sum_{n=0}^\infty {n \brace m} \cdot z^n, \\
z^{\overline{m}} &= \sum_{n=0}^\infty {m \brack n} \cdot z^n, \\
(e^z-1)^m &= m! \sum_{n=0}^\infty {n \brace m} \cdot \frac{z^n}{n!}, \\
\left(\log \frac{1}{1-z}\right)^m &= m! \sum_{n=0}^\infty {n \brack m} \cdot \frac{z^n}{n!}, \\
\left(\frac{z}{\log (1+z)}\right)^m &= \sum_{n=0}^\infty \frac{{m \brace m-n}}{ {m-1 \choose n} } \cdot \frac{z^n}{n!}, \\
\left(\frac{z}{1-e^{-z}}\right)^m &= \sum_{n=0}^\infty \frac{{m \brack m-n}}{ {m-1 \choose n} } \cdot \frac{z^n}{n!}.
\end{aligned}
$$
W dwóch ostatnich wzorach dla $n \ge m$ zerują się jednocześnie licznik i mianownik, więc iloraz należy rozumieć jako wielomian zmiennej $m$ (w tej postaci wzory są prawdziwe dla wszystkich $m$).

Wzory (7.53)–(7.56): dwuzmienne,
$$
\begin{aligned}
\exp (z + wz) &= \sum_{m=0}^\infty \sum_{n=0}^\infty {n \choose m} w^m \cdot \frac{z^n}{n!}, \\
\exp (w(e^z - 1)) &= \sum_{m=0}^\infty \sum_{n=0}^\infty {n \brace m} w^m \cdot \frac{z^n}{n!}, \\
\frac{1}{(1-z)^w} &= \sum_{m=0}^\infty \sum_{n=0}^\infty {n \brack m} w^m \cdot \frac{z^n}{n!}, \\
\frac{1-w}{\exp(wz-z) - w} &= \sum_{m=0}^\infty \sum_{n=0}^\infty \left\langle {n \atop m} \right\rangle w^m \cdot \frac{z^n}{n!}.
\end{aligned}
$$
Dla $w = 1$ drugi z nich daje wykładniczą funkcję tworzącą [[liczby-bella|liczb Bella]], $\exp(e^z - 1)$.

%% Poprawki względem LaTeXu: w (7.45) mianownik miał nadmiarowy nawias zamykający („(-1)^m z^2)”) – usunięto. Dopisano zdanie o rozumieniu ilorazu w (7.51) i (7.52) jako wielomianu w m (dla m = n+1, …, 2n+1 wzory sprawdzone wprost, a ich zgodność jako wielomianów dla n ≤ 5 przez interpolację). W LaTeXu liczby Stirlinga I rodzaju były zapisane makrem \stirlingone, a Eulera \eulerone; tu odpowiednio {n \brack k} i ⟨n k⟩. Wszystkie wzory (7.43)–(7.56) sprawdzone numerycznie: szeregi do z^11, m do 6, w = 3; liczby Eulera także zliczaniem permutacji z k wzniesieniami (n ≤ 6). Zdanie o liczbach Bella dla w = 1 dopisane. %%
%% TODO (źródła): brakuje notatki w zrodla/ i wpisu w bibliografia.bib dla klucza wilf1994. %%
