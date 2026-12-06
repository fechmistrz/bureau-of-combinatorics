# Działania na funkcjach tworzących

Niech $\{a_n\}_{n=0}^\infty$ będzie nieskończonym ciągiem liczb, zaś
$$
A(z) = a_0 + a_1 z + a_2 z^2 + \ldots = \sum_{n = 0}^\infty a_n z^n
$$
stowarzyszoną z nim funkcją tworzącą.
Współczynnik $a_n$ stojący przy $z^n$ w $A(z)$ oznacza się często przez $[z^n]A(z)$.
Tam, gdzie to możliwe, funkcje tworzące oznacza się wielkimi literami, a stowarzyszone z nimi ciągi małymi.
Funkcję tworzącą skraca się też do „ft”, jak Wilf^[ [[wilf1994|Wilf (1994)]], s. 23 ].

Niech szeregi potęgowe $A(z)$ i $B(z)$ będą ft ciągów $a_n$ i $b_n$, dopóki nie zaznaczono inaczej.
Poniżej opisano działania, które można na nich wykonywać.

## Kombinacje liniowe

Szeregi potęgowe tworzą przestrzeń liniową nad ciałem $\mathbb C$, więc można je dodawać oraz mnożyć przez skalary (jak Wilf^[ [[wilf1994|Wilf (1994)]], s. 31 ] i Charalambides[^charalambides194]):
$$
\sum_{n = 0}^\infty (\alpha a_n + \beta b_n) z^n = \alpha A(z) + \beta B(z).
$$
Zamiana zmiennej $z$ na jej stałą wielokrotność $\lambda z$,
$$
\sum_{n = 0}^\infty \lambda^n a_n z^n = A(\lambda z),
$$
jest szczególnie użyteczna dla $\lambda = -1$.

## Przesunięcie w prawo albo w lewo

Przemnożenie funkcji tworzącej przez $z^m$ odpowiada dopisaniu $m$ zer na początku ciągu, który ta funkcja koduje.
Operacja przeciwna, usunięcie początkowych $m$ wyrazów ciągu, polega na odjęciu „głowy” szeregu (tak, by został tylko „ogon”) i podzieleniu całości przez $z^m$:
$$
\begin{aligned}
\sum_{n = 0}^\infty a_{n - m} z^n &= z^m A(z) && (a_k = 0 \text{ dla } k < 0), \\
\sum_{n = 0}^\infty a_{n + m} z^n &= \frac{A(z) - a_0 - a_1z - \ldots - a_{m-1}z^{m-1}}{z^m}.
\end{aligned}
$$

## Różniczkowanie

Często potrzebna jest funkcja tworząca dla iloczynu ciągu $a_n$ oraz $n$, a ogólniej pewnego wielomianu od $n$.
Do tego służy różniczkowanie:
$$
\sum_{n = 0}^\infty n a_{n} z^n = z A'(z).
$$

Regułę w jej ogólniejszej wersji podaje Wilf^[ [[wilf1994|Wilf (1994)]], s. 35 ]: jeśli $P$ jest wielomianem jednej zmiennej, to
$$
\sum_{n = 0}^\infty P(n) a_{n} z^n = P \left( z \frac{\mathrm{d}}{\mathrm{d}z} \right) A(z).
$$

Funkcje tworzące nie są dokładnie tym samym, co „surowe” formalne szeregi potęgowe: jeżeli szereg przedstawiający $A(z)$ zbiega wewnątrz pewnego koła do funkcji analitycznej, to za $z$ można podstawić dowolną liczbę z tego koła.
Wilf^[ [[wilf1994|Wilf (1994)]], s. 35 ] podaje przykład, który to tłumaczy.

Znaleźć wzór na sumę kwadratów pierwszych $n$ liczb naturalnych,
$$
1^2 + 2^2 + \ldots + n^2.
$$

Rozwiązanie. Zaczyna się od wzoru na sumę szeregu geometrycznego,
$$
\sum_{k=0}^n x^k = \frac{x^{n+1}-1}{x-1},
$$
różniczkuje się go dwukrotnie (za każdym razem operatorem $x \frac{\mathrm{d}}{\mathrm{d}x}$), a następnie podstawia $x = 1$:
$$
\begin{aligned}
s_n = \sum_{k=0}^n k^2
&= \left . x \frac{\mathrm{d}}{\mathrm{d}x} \, x \frac{\mathrm{d}}{\mathrm{d}x} \, \frac{x^{n+1}-1}{x-1} \right |_{x=1} \\
&= \left . x \frac{\mathrm{d}}{\mathrm{d}x} \, \frac{n x^{n+2} - (n+1) x^{n+1} + x}{(x-1)^2} \right |_{x=1} \\
&= \left . \frac{x \left((-2 n^2-2n+1) x^{n+1}+n^2 x^{n+2}+(n+1)^2 x^{n}-x-1\right)}{(x-1)^3} \right |_{x=1} \\
&= \frac{1}{6} n (n+1) (2n+1).
\end{aligned}
$$
Wyrażenia pośrednie mają mianownik, który zeruje się dla $x = 1$, więc ostatnie przejście należy rozumieć jako granicę przy $x \to 1$; wyrażenie po lewej stronie jest wielomianem $\sum_k k^2 x^k$, dlatego ta granica jest po prostu jego wartością w punkcie $x = 1$.

Ten sam wzór wyprowadza się inaczej w notatce [[proste-ciagi-i-ich-funkcje-tworzace|Proste ciągi i ich funkcje tworzące]] (przez sumy częściowe); inne sumy tego rodzaju są w [[drobne-problemy-o-sumach|Drobnych problemach o sumach]].

## Całkowanie

Całkowanie pozwala dzielić składniki przez $n$:
$$
\sum_{n = 1}^\infty \frac{a_{n-1}}{n} z^n = \int_0^z A(t) \,\mathrm{d}t.
$$
Jeśli najpierw przesunie się $A(z)$ o jedno miejsce w lewo, a dopiero potem przecałkuje, dostaje się funkcję tworzącą dla $a_n / n$ (taką poradę dają Graham, Knuth i Patashnik):
$$
\sum_{n = 1}^\infty \frac{a_n}{n} z^n = \int_0^z \frac{A(t) - a_0}{t} \,\mathrm{d}t.
$$

## Złożenie

Złożenie dwóch funkcji tworzących, $A(B(z))$, ma sens, gdy $A$ jest wielomianem lub $B(0) = 0$.
Jeśli $A(0) = 0$, to „odwrotność”, czyli szereg $B$ taki, że $A(B(z)) = B(A(z)) = z$, istnieje wtedy i tylko wtedy, gdy $a_1 \neq 0$, jak pisze Aigner^[ [[aigner2007|Aigner, A course in enumeration]], s. 55 ].
W szczególności, jeśli taka odwrotność istnieje, to jest dokładnie jedna.

## Splot

Przemnożenie przez siebie funkcji $A(z)$ i $B(z)$ odpowiada splataniu ciągów (Wilf^[ [[wilf1994|Wilf (1994)]], s. 31, 36 ], Charalambides[^charalambides194]):
$$
\sum_{n = 0}^\infty \left(\sum_{k=0}^n a_k b_{n-k}\right) z^n = A(z) \cdot B(z).
$$
W analizie operacja ta jest znana jako iloczyn Cauchy'ego.
Łatwo wywnioskować stąd, co dzieje się przy mnożeniu większej liczby funkcji:
$$
\sum_{n = 0}^\infty \left(\sum_{n_1 + \ldots + n_k = n} a_{n_1} a_{n_2} \cdot \ldots \cdot a_{n_k}\right) z^n = A(z)^k.
$$

%% Poprawki względem LaTeXa: indeks ciągu zaczynał się od n = 1 ({a_n}_{n=1}^∞), choć szereg zaczyna się od a_0 – zmieniono na n = 0; w zamianie zmiennej stało F(λz) zamiast A(λz); w regule Wilfa operator miał postać P(x d/dx) A(z) przy zmiennej z – zmieniono na z d/dz; w tytule przykładu „sumą kwadratów” zamiast „sumę”; w przesunięciu dopisano umowę a_k = 0 dla k < 0. Pominięto niepodpisany cytat „Różniczkowanie jest tym, co pozwala nam to zrobić” oraz pierwsze zdanie LaTeXa („Funkcje tworzące nie są dokładnie tym samym, co formalne szeregi potęgowe”), które stało w sprzeczności z początkiem rozdziału; jego treść o podstawianiu liczb z koła zbieżności zachowano w sekcji o różniczkowaniu. Zdanie „obowiązująca od teraz aż do ostatniej strony książki” zastąpiono neutralnym. Wzór z całkowaniem po przesunięciu (drugi) dopisano z opisu słownego; wzór na A(z)^k miał w LaTeXu te same symbole a_{n_i}, co nie zmienia sensu. %%
%% Etykieta w LaTeXu przykładu: ex:sum_of_squares (wykorzystana w zadaniu o sumie kwadratów w notatce o prostych ciągach). Wszystkie wzory sprawdzone numerycznie na szeregach o losowych współczynnikach (kombinacje liniowe, przesunięcia, różniczkowanie z wielomianem n^2+3n, całkowanie, splot, A(z)^k, istnienie i jedyność odwrotności złożeniowej przy a_1 ≠ 0); rachunek z przykładu sprawdzony dla kilku n i x wymiernych, a wynik końcowy dla n < 30. %%

[^charalambides194]: [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 194
