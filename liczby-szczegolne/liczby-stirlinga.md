# Liczby Stirlinga

**Liczby Stirlinga** I i II rodzaju zliczają odpowiednio podziały zbioru skończonego na cykle i na niepuste podzbiory.
Wprowadził je James Stirling w pracy z 1753 roku^[ [[stirling1753|Stirling (1753)]] ]; później Masanobu Saka^[ [[saka1782|Saka (1782)]] ] („Morze uczenia matematyki”) odkrył je na nowo i nadał interpretację kombinatoryczną.
Jak piszą Graham, Knuth i Patashnik, używana tu notacja pochodzi od Karamaty^[ [[karamata1935|Karamata (1935)]] ].
Charalambides^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 319 ] podpowiada, że nazwę zaproponował Nielsen w 1906 roku.
Liczby Stirlinga pojawiają się też u Charalambidesa^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 278 ].

## Liczby II rodzaju

Symbol
$$
{n \brace k}
$$
oznacza liczbę sposobów podziału zbioru $n$-elementowego na $k$ niepustych podzbiorów.

Mamy ${n \brace n} = 1$ dla $n \ge 0$ oraz ${n \brace 1} = 1$ dla $n > 0$.
Z drugiej strony ${n \brace 0} = [n = 0]$, jak pisze Knuth, „przypadek (…) wymaga nieco zręczności”.
Inne szczególne wartości to ${n \brace 2} = 2^{n-1}-1$ (pierwszy zbiór składa się z $n$ i dowolnych, ale nie wszystkich liczb spośród $\{1, 2, \ldots, n-1\}$) oraz ${n \brace n-1} = {n \choose 2}$ (jeden zbiór składa się z dwóch elementów, pozostałe są singletonami).
Znalezienie ${n \brace 3}$ to ćwiczenie u Aignera^[ [[aigner2007|Aigner, A course in enumeration]], s. 23 ].

%% TODO: Chen, Koh s. 48 podają wprost odpowiedź ${n \brace 3} = \frac 12(3^{n-1} + 1) - 2^{n-1}$ oraz ${n \brace n-1} = {n \choose 2}$ i ${n \brace n-2} = {n \choose 3} + 3 {n \choose 4}$ (sprawdzone numerycznie). Notatki z LaTeXa o liczbach I rodzaju: Chen, Koh, ćwiczenia na s. 62: s(r,1) = (r-1)!, s(r,2) = (r-1)! (1 + 1/2 + ... + 1/(r-1)), s(r,r-1) = C(r,2), s(r,r-2) = r(r-1)(r-2)(3r-1)/24 (liczby bez znaku). Chen, Koh s. 48 – II rodzaju (przy rekurencjach). %%
%% W LaTeXu było „{n 1} = 1, nawet kiedy n = 0”, co jest fałszem (podział zbioru pustego na jeden niepusty podzbiór to 0); poprawione. %%

Niech $b_n$ oznacza $n$-tą [[liczby-bella|liczbę Bella]].
Pokazać, że
$$
\sum_{k=0}^n {n \brace k} = b_n.
$$

%% Etykieta w LaTeXu: stirling_two_bell. %%

Zadanie pochodzi od Aignera^[ [[aigner2007|Aigner, A course in enumeration]], s. 20 ].

## Liczby I rodzaju

Symbol
$$
{n \brack k}
$$
oznacza liczbę sposobów podziału zbioru $n$-elementowego na $k$ niepustych cykli („naszyjników”).

Istnieje jeden 1-cykl $[1]$, jeden 2-cykl $[1, 2] = [2, 1]$, ale dwa 3-cykle $[1, 2, 3] \neq [1, 3, 2]$.
Łatwo widać, że w ogólności jest $(n-1)!$ różnych $n$-cykli; zatem ${n \brack 1} = (n-1)!$ dla $n > 0$, ${n \brack n} = 1$ oraz ${n \brack n-1} = {n \choose 2}$.
Aigner^[ [[aigner2007|Aigner, A course in enumeration]], s. 27 ] dopowiada, że mamy też ${n \brack 2} = (n-1)! H_{n-1}$, gdzie $H_{n-1}$ oznacza liczbę harmoniczną.

Zachodzi ${n \brack k} \ge {n \brace k}$ dla całkowitych $n, k \ge 0$, bo z każdego zbioru można utworzyć co najmniej jeden cykl.

Pokazać, że
$$
\sum_{k=0}^n {n \brack k} = n!.
$$
Wskazówka: każdą permutację można rozłożyć jednoznacznie na cykle. Zadanie pochodzi od Aignera^[ [[aigner2007|Aigner, A course in enumeration]], s. 25 ].

%% Etykieta w LaTeXu: fvkdjfgvnserdovfndofbdo. %%

Niech $X_n$ oznacza zmienną losową, która zlicza liczbę cykli losowej permutacji zbioru $[n]$; zakłada się, że wszystkie permutacje są równie prawdopodobne.
Jaka jest wartość oczekiwana zmiennej $X_n$?

%% Etykieta w LaTeXu: aigner_1_51. %%

Rozwiązanie. Zadanie pochodzi od Aignera^[ [[aigner2007|Aigner, A course in enumeration]], s. 30 ]. Odpowiedzią są liczby harmoniczne, bo
$$
\mathbb{E} X_n = \frac{1}{n!} \sum_{k=0}^n k {n \brack k} = H_n.
$$

%% W LaTeXu w rozwiązaniu stało (1/n!) * {n 2} = H_n, co nie jest prawdą (prawidłowo: suma po k z k * {n k}); poprawione i sprawdzone numerycznie dla n ≤ 9. %%

## Rekurencje

Jak nietrudno się domyślić, podobieństwa w definicjach liczb Stirlinga I i II rodzaju sprawiają, że ich własności także są podobne.
Prawdziwe są na przykład proste rekurencje
$$
\begin{aligned}
{n \brace k} &= {n-1 \brace k-1} + k {n-1 \brace k}, \\
{n \brack k} &= {n-1 \brack k-1} + (n-1) {n-1 \brack k}
\end{aligned}
$$
ponieważ element $n$ albo mieści się w jednym z $k$ podzbiorów zbioru $\{1, 2, \ldots, n-1\}$, albo będzie jedynym elementem nowego zbioru.
Lovász^[ [[lovasz1993|Lovász, Combinatorial Problems and Exercises]], s. 16 ] pyta, jaką rekurencję spełniają liczby Stirlinga I i II rodzaju, a następnie prosi o znalezienie ich dla $n \le 6$.
Charalambides^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 26, 37 ] podaje dowód rekurencji dla liczb I rodzaju i każe znaleźć (jako ćwiczenie) liczbę Stirlinga drugiego rodzaju.

## Przekształcanie potęg

Pokazać, że zachodzą wzory przekształcania [[potegi-kroczace|potęg kroczących]] na zwykłe i na odwrót:
$$
\begin{aligned}
x^n &= \sum_{k} {n \brace k} x^{\underline{k}} = \sum_{k} {n \brace k} (-1)^{n-k} x^{\overline{k}}, \\
x^{\underline{n}} &= \sum_{k} {n \brack k} (-1)^{n-k} x^k, \\
x^{\overline{n}} &= \sum_{k} {n \brack k} x^k.
\end{aligned}
$$

%% Etykieta w LaTeXu: qqqwwweee. %%

Rozwiązanie. Zadanie pochodzi od Aignera^[ [[aigner2007|Aigner, A course in enumeration]], s. 20, 21, 26 ], Grahama, Knutha i Patashnika^[ [[grahamknuthpatashnik2011|Graham, Knuth, Patashnik, Matematyka konkretna]], s. 294 ] oraz Lovásza^[ [[lovasz1993|Lovász, Combinatorial Problems and Exercises]], s. 16 ].
Łatwo przekonać się o tym indukcyjnie.
Inne rozwiązanie zaczyna się od zauważenia, że każda funkcja $N \to X$ jest surjekcją na swój obraz, więc $x^n$, liczbę wszystkich funkcji, można rozbić na sumę, której składniki zliczają funkcje o obrazie $k$-elementowym.

Trzecia równość jest powodem, dla którego niektórzy nazywają wielkość ${n \brack k} (-1)^{n-k}$ liczbami Stirlinga I rodzaju (dla nich ${n \brack k}$ jest liczbą Stirlinga bez znaku).
Wzory te pojawiają się u Chena i Koha jako ćwiczenia^[ [[chenkoh1992|Chen, Koh, Principles and techniques in combinatorics]], s. 62, 63, 64 ] oraz u Charalambidesa^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 289 ].

## Wzory inwersji

Pokazać, że
$$
\begin{aligned}
\sum_k {n \brace k}{k \brack m}(-1)^{n-k} &= [m = n], \\
\sum_k {n \brack k}{k \brace m}(-1)^{n-k} &= [m = n].
\end{aligned}
$$

## Wzór Schlömilcha

Charalambides^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 290 ] twierdzi, że to wzór Schlömilcha:
$$
(-1)^{n-k} {n \brack k} = \sum_{r = 0}^{n-k} (-1)^r {n + r - 1 \choose k - 1} {2n - k \choose n - k - r} {n-k+r \brace r}.
$$

%% W LaTeXu lewa strona nie miała znaku (n-k), a górna granica sumy to n-l (l nie jest nigdzie zdefiniowane); poprawione na (-1)^{n-k} i n-k, sprawdzone numerycznie dla n ≤ 9. %%

## Wykładnicze funkcje tworzące

Charalambides^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 282 ] znajduje wykładnicze funkcje tworzące liczb Stirlinga: dla ustalonego $k$
$$
\begin{aligned}
\sum_{n=k}^\infty {n \brack k} \cdot \frac{z^n}{n!} &= \frac{1}{k!} \cdot \left[\log \frac{1}{1-z}\right]^k, \\
\sum_{n=k}^\infty {n \brace k} \cdot \frac{z^n}{n!} &= \frac{1}{k!} \cdot [e^z - 1]^k.
\end{aligned}
$$

%% W LaTeXu było 1/k zamiast 1/k! oraz [log(1+z)]^k przy liczbach bez znaku (TODO „sprawdzić czy konwencja znaków się zgadza”). Dla liczb ze znakiem (-1)^{n-k}[n k] funkcją tworzącą jest [log(1+z)]^k / k!. Obie wersje sprawdzone numerycznie. %%

%% TODO (źródła): brakuje notatek w zrodla/ i wpisów w bibliografia.bib dla kluczy stirling1753, saka1782, karamata1935. %%
