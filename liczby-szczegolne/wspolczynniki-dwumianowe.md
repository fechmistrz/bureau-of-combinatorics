# Współczynniki dwumianowe

**Współczynnik dwumianowy** ${n \choose k}$, znany też jako **symbol Newtona**, wyraża liczbę sposobów, na które można wybrać $k$ elementów ze zbioru liczącego $n$ elementów.

Współczesną notację wprowadził Andreas von Ettingshausen w 1826 roku, chociaż same liczby były znane kilkaset lat wcześniej.
Hinduski matematyk Mahawira podał wzory na liczbę permutacji i kombinacji już około 850 roku, a Bhaskaracharya pisał o nich około 1150 roku w *Lilavati*.
Symetrię współczynników zauważył około 1140 roku rabin Abraham ibn Ezra, a zwarty wzór podał w 1321 roku Lewi ben Gerson, znany też jako Gersonides^[ [Combinatorics](https://en.wikipedia.org/wiki/Combinatorics#History) w angielskiej Wikipedii. ].
Wśród współczesnych opracowań warto wymienić Chena i Koha^[ [[chenkoh1992|Chen, Koh, Principles and techniques in combinatorics]], s. 69–117 ].

%% Z LaTeXa (\index): symbol!Newtona (zobacz współczynnik dwumianowy), współczynnik dwumianowy (zakres całej sekcji), reguła dodawania. %%
%% Notatki historyczne z LaTeXa: Charalambides s. 111, 115; Vandermonde 1772 – notacja dla silni; Bernoulli 1713 – wzór dwumianowy; pierwsza notacja dla symbolu Newtona – Euler, obecnie używana notacja – Raabe 1851. Wolfram podaje te daty dla wielomianów/liczb Bernoulliego: Euler (1755, 1769, 1781) – nazwa „liczby Bernoulliego”; Klügel (1823) i von Staudt (1840); Raabe (1848, 1851) – nazwa „wielomiany Bernoulliego”. Suma C(n,k) = 2^n: Charalambides s. 116. Suma (-1)^(r-k) C(n,k) = C(n-1,k-1): Charalambides s. 95. %%
%% TODO: https://math.stackexchange.com/questions/3085/a-comprehensive-list-of-binomial-identities %%

## Definicja i rozszerzenia

Zachodzi
$$
{n \choose k} = \frac{n(n-1) \cdot \ldots \cdot (n-(k-1))}{k (k-1) \cdot \ldots \cdot 1}.
$$
Kombinatoryczna interpretacja dopuszcza tylko nieujemne liczby całkowite w górnym oraz dolnym indeksie, ale ograniczenia te łatwo usuwają się:
$$
{r \choose k} = \begin{cases}
r^{\underline{k}} / k! & k \ge 0 \text{, całkowite} \\
0 & k < 0 \text{, całkowite}
\end{cases}
$$
gdzie $r^{\underline{k}}$ oznacza [[potegi-kroczace|potęgę ubywającą]].

%% W LaTeXu po lewej stronie było n, po prawej r (literówka), oraz zabłąkany tekst „3.1.1” przy wzorze wyżej. %%

## Wzór dwumianowy Newtona

**Wzór dwumianowy Newtona** (1676): jeśli $n \ge 0$ jest całkowite lub jeśli $|x / y| < 1$, mamy równość
$$
(x+y)^n = \sum_k {n \choose k} x^k y^{n-k}.
$$
Powyższy wzór jest powodem, dlaczego współczynniki dwumianowe nazywa się właśnie tak, a nie inaczej.

Dwa proste zadania:

- Pokazać, że $\sum_{k=0}^n {n \choose k} = 2^n$.
- Pokazać, że $\sum_{k=0}^n k {n \choose k} = n 2^{n-1}$.

%% Wskazówki z LaTeXa: pierwsze – Chen, Koh s. 71, 72; drugie – rozwinąć (1+y)^n, zróżniczkować, podstawić y = 1. %%

## Trójkąt Pascala

Współczynniki dwumianowe można ustawić w **trójkąt Pascala**, nazwany tak na cześć Blaise'a Pascala, który napisał o nich rozprawę *„Traité du triangle arithmétique avec quelques autres petits traitez sur la mesme matière”* w 1654 roku.
W Chinach mówi się na niego trójkąt Yang Huia, ponieważ ten odkrył go w 1261 roku, jak podaje Chen i Koh^[ [[chenkoh1992|Chen, Koh, Principles and techniques in combinatorics]], s. 77 ].

Na ile sposobów można wybrać $k$-elementowy podzbiór zbioru $[n]$ tak, by nie zawierał pary kolejnych liczb całkowitych?

%% Etykieta w LaTeXu: podzbiory_bez_pary_kolejnych. Zadanie pochodzi od Aignera^[ćwiczenie 1.8] i Charalambidesa^[przykład 2.28]. Wskazówki z LaTeXa: f(n,k) = C(n-k+1,k), suma po k daje F_{n+2} (liczby Fibonacciego); sprawdzone zliczaniem dla n ≤ 12. %%

Zadanie pochodzi od Aignera^[ [[aigner2007|Aigner, A course in enumeration]], ćwiczenie 1.8 ] i Charalambidesa^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], przykład 2.28 ]; rozwiązanie z bijekcją jest w notatce o [[kombinacje|kombinacjach]].

## Podstawowe tożsamości

*Reguła symetrii.* Dla całkowitych $k$, $n$, $n \ge 0$,
$$
{n \choose k} = {n \choose n-k}.
$$
Ten wzór ma prostą interpretację kombinatoryczną: wybierając $k$ przedmiotów ze zbioru $n$-elementowego, jednocześnie wybiera się pozostałe $n-k$ przedmiotów.

*Tożsamość pochłaniania.* Dla całkowitego $k \neq 0$,
$$
{n \choose k} = \frac{n}{k} {n-1 \choose k-1}.
$$

*Reguła dodawania*^[ [[chenkoh1992|Chen, Koh, Principles and techniques in combinatorics]], s. 19 ]. Dla całkowitego $k$,
$$
{n \choose k} = {n-1 \choose k-1} + {n-1 \choose k}.
$$
Kiedy $n$ też jest całkowite, można podać dowód kombinatoryczny: żeby spośród $n$ osób wybrać $k$-osobową drużynę, można wziąć najstarszą osobę i dobrać do niej $k-1$ graczy albo wziąć $k$ osób, pomijając za każdym razem tę najstarszą osobę.
(Wykorzystano tu regułę dodawania, tak jak Aigner^[ [[aigner2007|Aigner, A course in enumeration]], s. 5 ].)

%% W LaTeXu było odwołanie do strony z regułą dodawania (\pageref{rule_of_sum}); tu pominięte. %%

*Sumowanie po górnym indeksie.* Dla całkowitych $m, n \ge 0$,
$$
\sum_{k=0}^{n} {k \choose m} = {n+1 \choose m+1}.
$$
(Jeśli chce się ze zbioru $n+1$ biletów ponumerowanych $0, 1, \ldots, n$ wybrać $m+1$ biletów, to na ${k \choose m}$ sposobów wybiera się je tak, żeby największy był bilet $k$.)
Chen i Koh^[ [[chenkoh1992|Chen, Koh, Principles and techniques in combinatorics]], s. 79 ] nazywają to tożsamością Chu Shih-Chieh; w literaturze angielskiej jest też nazywana *hockey-stick identity*.

%% https://math.stackexchange.com/questions/1490794/proof-of-the-hockey-stick-zhu-shijie-identity-sum-limits-t-0n-binom-tk %%

Oprócz sumowania górnego jest też *sumowanie równoległe*: dla całkowitego $n$
$$
\sum_{k \le n} {r+k \choose k} = {r+n+1 \choose n}.
$$
Powyższe również jest nazywane tożsamością Chu Shih-Chieh.

%% W LaTeXu wzór miał postać sum_{k=-\infty}^n C(n+k,k) = C(n+k+1,n), z k po obu stronach i bez r; poprawiono według Grahama, Knutha i Patashnika i sprawdzono numerycznie. %%

Boki trójkąta równobocznego podzielono na $n+1$ równych odcinków, po czym poprowadzono wszystkie proste równoległe do boków, które przechodzą przez któryś z nowych punktów.
Pokazać, że wewnątrz trójkąta widać $3 {n + 3 \choose 4}$ równoległoboków.
Problem pojawił się na singapurskiej olimpiadzie matematycznej w 1989 roku, patrz Chen i Koh^[ [[chenkoh1992|Chen, Koh, Principles and techniques in combinatorics]], s. 82 ].

*Negowanie górnego indeksu.* Dla całkowitego $k$,
$$
{n \choose k} = (-1)^{k} {k-n-1 \choose k}.
$$

## Tożsamość Cauchy'ego

*Tożsamość Cauchy'ego.* Dla całkowitego $n$,
$$
\sum_k {r \choose k}{s \choose n-k} = {r+s \choose n}.
$$
Tożsamość była znana w Chinach już na początku XIV wieku.
Czasami określa się ją jako *splot Vandermonde'a*, ponieważ [[alexander-vandermonde|Alexander Vandermonde]] napisał o niej ważną pracę *„Mémoire sur les irrationnelles des différents ordres avec une application au cercle”*.
Istnieje prosty dowód tej równości: aby wybrać $n$ osób z grupy $r$ mężczyzn oraz $s$ kobiet, należy wybrać $k$ panów oraz $n-k$ pań.
Więcej można przeczytać u Chena i Koha^[ [[chenkoh1992|Chen, Koh, Principles and techniques in combinatorics]], s. 74 ].

Patrz też: Charalambides^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 94, 105 ], który nazywa tak zupełnie inny wzór dla potęg kroczących.

%% Z LaTeXa: matematyka konkretna 197. %%

## Uogólnione szeregi

Książka Grahama, Knutha i Patashnika^[ [[grahamknuthpatashnik2011|Graham, Knuth, Patashnik, Matematyka konkretna]], s. 230 ] wprowadza uogólniony szereg dwumianowy oraz uogólniony szereg wykładniczy, które są źródłem nowych tożsamości ze współczynnikami dwumianowymi.
Nie wydają się zbyt ciekawe, dlatego podana jest tylko definicja:
$$
\begin{aligned}
B_t(z) &= \sum_{k \ge 0} (tk)^{\underline{k-1}} \frac{z^k}{k!}, \\
E_t(z) &= \sum_{k \ge 0} (tk+1)^{k-1} \frac{z^k}{k!}.
\end{aligned}
$$

Szereg $B_1(z) = 1/(1-z)$ nie jest ciekawy, ale w rozwinięciu $B_2$ pojawiają się [[liczby-catalana|liczby Catalana]].
Szereg $E_1(z)$ jest związany z funkcją W Lamberta, spełnia $E_1(z) = \exp(z E_1(z))$ i mamy:
$$
E_1(z) = 1 + z + \frac{3}{2}z^2 + \frac{8}{3}z^3 + \frac{125}{24}z^4 + \ldots
$$

## q-analogi

Zachodzi
$$
x^n = \sum_{k=0}^n {n \choose k} (x-1)^k,
$$
i wzór ten prowadzi do $q$-analogów współczynników dwumianowych, silni, liczb Stirlinga, tożsamości Vandermonde'a i niewiadomo, czego jeszcze.
Naszkicowane są tylko podstawowe definicje; po więcej $q$-opowieści trzeba zajrzeć do Aignera^[ [[aigner2007|Aigner, A course in enumeration]], s. 36–43 ].
Niech
$$
g_n(x) := \prod_{k=0}^{n-1} (x - q^{k}),
$$
gdzie $q$ traktuje się jako niewiadomą albo liczbę zespoloną.
Można zapisać:
$$
x^n = \sum_{k=0}^n \begin{bmatrix}n\\k\end{bmatrix}_{q} \cdot g_k(x),
$$
a liczby stojące przed $g_k$ nazywa się współczynnikami Gaussa.
Po co się nimi zajmować? Pozwalają wyrazić funkcję tworzącą [[partycje|partycji]].
Więcej wzorów, także o $q$-liczbach Stirlinga i Laha, jest w notatce [[q-analogi]].

%% W LaTeXu było g_n(x) = prod (x - q^{k-1}); poprawione na q^k i sprawdzone numerycznie. %%
%% Wszystkie tożsamości w tej notatce sprawdzone numerycznie. %%
