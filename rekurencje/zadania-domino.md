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

Wzór znaleźli niezależnie w 1961 roku Temperley i Fisher^[ [[temperleyfisher1961|Temperley, Fisher, Dimer problem in statistical mechanics—an exact result]] ] oraz Kasteleyn^[ [[kasteleyn1961|Kasteleyn, The statistics of dimers on a lattice: I. The number of dimer arrangements on a quadratic lattice]] ].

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

%% Etykieta w LaTeXu to knuth_p415_24: prawdopodobnie źródło zadania (Knuth lub Graham, Knuth, Patashnik, s. 415, zad. 24). Sprawdzić i dodać przypis. %%

Na ile sposobów można zbudować kolumnę rozmiaru $2 \times 2 \times n$ z cegieł rozmiaru $2 \times 1 \times 1$?
