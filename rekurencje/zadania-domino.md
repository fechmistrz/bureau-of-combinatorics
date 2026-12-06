# Zadania o układaniu domina

**Układanie domina** to pokrywanie obszaru kostkami domina rozmiaru $2 \times 1$ tak, by się nie nakładały i nie zostawiały luk.
Poniższe zadania dotyczą liczby takich pokryć.

## Wąskie prostokąty

%% BRAKUJE ROZWIĄZANIA do obu zadań %%

- Na ile sposobów $T_n$ można rozciąć prostokąt rozmiaru $2 \times n$ na kamienie domina rozmiaru $2 \times 1$?
- Na ile sposobów $T_n$ można rozciąć prostokąt rozmiaru $3 \times n$ na kamienie domina rozmiaru $2 \times 1$?

## Dowolne prostokąty

Niech $a_{m,n}$ oznacza liczbę sposobów podziału prostokąta $m \times n$ na kamienie domina.

%% Etykieta w LaTeXu: temperley_fisher_kasteleyn. W LaTeXu zadanie było postawione mocniej, jako funkcja tworząca z wagą x dla kamieni pionowych i y dla poziomych: 2^{mn/2} ∏∏ ((x cos(jπ/(m+1)))^2 + (y cos(kπ/(n+1)))^2)^{1/4}, gdzie współczynnik przy x^j y^k to liczba podziałów z j pionowymi i k poziomymi kamieniami (m to liczba wierszy, kamień pionowy zajmuje dwa wiersze). Wzór sprawdzony numerycznie (zliczanie pokryć dla 2×2, 2×3, 3×4, 4×4, 4×5, 6×6); wersja poniżej to przypadek x = y = 1. %%

Udowodnić, że
$$
a_{m,n} = 2^{mn/2} \prod_{j=1}^{m} \prod_{k=1}^{n} \left(\cos^2 \frac{j\pi}{m+1} + \cos^2 \frac{k\pi}{n+1}\right)^{1/4}.
$$

Wzór znaleźli niezależnie w 1961 roku [[harold-temperley|Harold Temperley]] i [[michael-fisher|Michael Fisher]]^[ [[temperleyfisher1961|Temperley, Fisher, Dimer problem in statistical mechanics—an exact result]] ] oraz [[pieter-kasteleyn|Pieter Kasteleyn]]^[ [[kasteleyn1961|Kasteleyn, The statistics of dimers on a lattice: I. The number of dimer arrangements on a quadratic lattice]] ].

%% TODO (osoby): brakuje notatek w osoby/ dla harold-temperley, michael-fisher, pieter-kasteleyn (w LaTeXu \index[persons] przy rozwiązaniu zadania temperley_fisher_kasteleyn; linki są na razie czerwone). %%

Graham, Knuth, Patashnik^[ [[grahamknuthpatashnik2011|Graham, Knuth, Patashnik, Matematyka konkretna]], s. 420 ] piszą: *„to jest trudny problem, naprawdę wybiegający poza ramy tej książki. Może wystarczy, jeśli sprawdzisz to wyrażenie dla $m = 3, n = 4$”*.

%% TODO: Aigner 451–459, stała Catalana (chyba niezwiązana z liczbami Catalana) %%

Lovász^[ [[lovasz1993|Lovász, Combinatorial Problems and Exercises]], s. 38, 39 ] prosi o znalezienie tego wzoru oraz granicy
$$
\lim_{n\to \infty} \frac{\log a_{n, n}}{n^2}.
$$

## Diament Azteków

Było pewną niespodzianką, że liczba parkietaży kształtu znanego jako „diament Azteków” ma zgrabniejsze wyrażenie.
Udowodnić, że diament Azteków rzędu $n$ liczący sobie $2n(n+1)$ kwadratowych komórek można pokryć na
$$
2^{n(n+1)/2}
$$
sposobów płytkami domina $1 \times 2$.

Opowiada o tym Aigner^[ [[aigner2007|Aigner, A course in enumeration]], s. 44–50 ]; pierwszy dowód podali Elkies, Kuperberg, Larsen i Propp^[ [[elkies1992|Elkies, Kuperberg, Larsen, Propp, Alternating-sign matrices and domino tilings. I]] ].

%% For those who are interested in the history of enumeration, the article of Biggs is a valuable source. %%

## Cegły w przestrzeni

Na ile sposobów można zbudować kolumnę rozmiaru $2 \times 2 \times n$ z cegieł rozmiaru $2 \times 1 \times 1$?

Zadanie pochodzi od Grahama, Knutha i Patashnika^[ [[grahamknuthpatashnik2011|Graham, Knuth, Patashnik, Matematyka konkretna]], zadanie 24, s. 415 ].

Rozwiązanie. Niech $a_n$ będzie szukaną liczbą, a $b_n$ liczbą sposobów zbudowania mniejszej kolumny, z wycięciem $2 \times 1 \times 1$ na górze (czyli takiej, której najwyższa warstwa $2 \times 2$ ma tylko dwa pola); dla $n < 0$ przyjmuje się $a_n = b_n = 0$.
Otrzymuje się
$$
\begin{aligned}
a_n &= 2a_{n-1} + 4b_{n-1} + a_{n-2} + [n=0], \\
b_n &= a_{n-1} + b_{n-1}.
\end{aligned}
$$
Funkcje tworzące (patrz [[rozwiazywanie-rekurencji-funkcjami-tworzacymi|Rozwiązywanie rekurencji funkcjami tworzącymi]]) spełniają równania
$$
\begin{aligned}
A(z) &= 2zA(z) + 4zB(z) + z^2 A(z) + 1, \\
B(z) &= zA(z) + zB(z),
\end{aligned}
$$
i stąd
$$
A(z) = \frac{1-z}{(1+z)(1-4z+z^2)}.
$$
Początkowe wyrazy ciągu $a_n$ to $1$ (dla $n = 0$), $2$, $9$, $32$, $121$, $450$, $1\,681$, $6\,272$, $23\,409$, $87\,362$, $326\,041$ ([A006253](https://oeis.org/A006253) w OEIS).
Jak stwierdził Kaplansky: *„niespodziewanie $a_{2n}$ jest równe kwadratowi liczby podziałów prostokąta $3 \times 2n$ kamieniami domina”*.

%% Etykieta w LaTeXu: knuth_p415_24; źródło zadania (Graham, Knuth, Patashnik, zadanie 24, s. 415) wynika z nagłówka rozwiązania w solucje.tex funkcji tworzących. Sprawdzone: liczby cegieł zliczaniem dla n ≤ 6 (1, 2, 9, 32, 121, 450, 1681); b_n zliczaniem dla n = 1, …, 6 (1, 3, 12, 44, 165, 615); układ rekurencji i funkcja tworząca A(z) dla wyrazów do n = 11; zdanie Kaplansky'ego dla n ≤ 5 (liczba podziałów prostokąta 3×2n: 1, 3, 11, 41, 153, 571; kwadraty: 1, 9, 121, 1681, 23409, 326041). W LaTeXu rozwiązanie leżało w osobnym pliku z rozwiązaniami rozdziału o funkcjach tworzących. Numer A006253 z LaTeXa zgadza się z opisem w OEIS (liczba pokryć pudełka 2×2×n cegłami 2×1×1); zgodność początkowych wyrazów sprawdzona własnym zliczaniem, nie z listą w OEIS. %%
