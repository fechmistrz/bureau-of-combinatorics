# Liczby Catalana

**Liczby Catalana** to ciąg $c_n$, gdzie $c_n$ jest liczbą słów Dycka o długości $2n$.

Ciąg Catalana został opisany po raz pierwszy w osiemnastym wieku przez Leonharda Eulera, którego interesowało, ile jest triangulacji wielokąta foremnego.
Ponieważ [[eugene-catalan|Eugène Catalan]] odkrył (kiedy pracował nad [[wieze-hanoi|wieżami Hanoi]] (!)), że wyrazy tego ciągu opisują liczbę wyrażeń w nawiasach, dzisiaj nazywa się go właśnie ciągiem Catalana; tak zasugerował John Riordan w recenzji pracy Motzkina z 1948 roku ([MR24411](https://mathscinet.ams.org/mathscinet-getitem?mr=24411)).

Patrz też Chen i Koh^[ [[chenkoh1992|Chen, Koh, Principles and techniques in combinatorics]], s. 93 ].

## Słowa Dycka

Skończony ciąg nawiasów otwierających $($ oraz zamykających $)$ połączonych w pary tak, że nawiasy otwierające występują zawsze przed odpowiadającymi im nawiasami zamykającymi, nazywa się **słowem Dycka**.
Liczbę słów Dycka o długości $2n$ oznacza się przez $c_n$ i nazywa $n$-tą liczbą Catalana.

%% TODO: sprawdzić Charalambides, Enumerative combinatorics, s. 100 (nawiasy). %%

## Zależność rekurencyjna

Pokazać, że ciąg $c_n$ spełnia zależność rekurencyjną
$$
c_{n+1} = \sum_{k=0}^n c_k c_{n-k}
$$
z warunkiem początkowym $c_0 = 1$, a następnie rozwiązać ją.

%% Etykieta w LaTeXu: catalan_recurrence (eqn:catalan_definition). TODO z LaTeXa: Charalambides, strona 196. %%

Rozwiązanie. Funkcja tworząca $C(z)$ spełnia równanie $C(z) = 1 + z C(z)^2$, więc
$$
C(z) = \frac{1 \pm \sqrt{1-4z}}{2z}.
$$
Bierze się rozwiązanie z minusem, bo tylko wtedy $c_0 = \lim_{z \to 0} C(z) = 1$.
Mamy
$$
\sqrt{1-4z} = \sum_{n=0}^\infty {1/2 \choose n} (-4z)^n = 1 - \sum_{n=1}^\infty \frac{1}{2n-1}{2n \choose n} z^n,
$$
co po wstawieniu do definicji szeregu $C(z)$ daje
$$
C(z) = \sum_{n=0}^\infty {2n \choose n} \frac{z^n}{n+1},
$$
czyli $c_n = \frac{1}{n+1}{2n \choose n}$.

## Inne interpretacje

Poniższe zadania polegają na zinterpretowaniu liczb Catalana bez słów Dycka.

- Pokazać, że pełnych drzew binarnych z $n + 1$ liśćmi jest $c_n$.
- Pokazać, że monotonicznych (biegnących w prawo lub do góry) ścieżek z dolnego lewego wierzchołka do górnego prawego w kwadracie $n \times n$ tak, by nie przekroczyć przekątnej, jest $c_n$. Takie ścieżki bez ograniczenia przekątnej zlicza zadanie w notatce o [[regula-bijekcji|regule bijekcji]].
- Pokazać, że triangulacji $(n+2)$-kąta wypukłego jest $c_n$. To ćwiczenie pojawia się u Charalambidesa^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 229 ].

To tylko niektóre interpretacje; wiele więcej można znaleźć u Stanleya^[ [[stanley1999|Stanley (1999)]] ].

%% W LaTeXu żadne z tych trzech zadań nie miało rozwiązania. Drugie było kontynuacją zadania chenkoh_205670489; ciąg dalszy: Aigner s. 300–305 (jest tam ścieżka Motzkina). Wszystkie trzy interpretacje sprawdzone zliczaniem. %%

## Funkcja tworząca

Znaleźć funkcję tworzącą liczb Catalana.

Rozwiązanie. Patrz zależność rekurencyjna wyżej: $C(z) = \dfrac{1 - \sqrt{1-4z}}{2z}$.

## Centralne współczynniki dwumianowe

Dla ciągu $d_n = {2n \choose n}$ i funkcji $D(z) := \sum_n d_n z^n$ bezpośredni rachunek pokazuje, że
$$
n d_n = 4n d_{n-1} - 2 d_{n-1},
$$
co oznacza
$$
\begin{aligned}
D'(z) &= 4(z D(z))' - 2D(z) \\
D'(z) &= 4 z D'(z) + 2 D(z) \\
[\log D(z)]' &= \frac{D'(z)}{D(z)} = \frac{2}{1-4z} = -\frac 12 [\log (1-4z)]',
\end{aligned}
$$
a po scałkowaniu nieoznaczonym (stała wynika z $D(0) = 1$) dostaje się
$$
\log D(z) = - \frac 12 \log (1-4z), \qquad D(z) = \frac{1}{\sqrt{1-4z}}.
$$
Dokładnie to samo robi Aigner^[ [[aigner2007|Aigner, A course in enumeration]], s. 58 ].

%% W LaTeXu ten rachunek był podpisany jako C(z) i c_n = C(2n,n), czyli tymi samymi symbolami co liczby Catalana, a dotyczy centralnych współczynników dwumianowych (funkcja tworząca 1/sqrt(1-4z)); symbole zmienione na d_n i D(z). %%

## Liczby Lobba

**Liczby Lobba** stanowią uogólnienie liczb Catalana. Liczba $l_{m,n}$ to liczba rozstawień $n+m$ otwartych oraz $n-m$ zamkniętych nawiasów tak, by otrzymany napis był początkiem jakiegoś słowa Dycka.

%% https://en.wikipedia.org/wiki/Dyck_language %%

## W przygotowaniu

- Aigner od s. 306, razem z ułamkami łańcuchowymi i macierzami Sheffera.
- Całkowa reprezentacja (Aigner, s. 289): $c_n = \dfrac{2^{2n+1}}{\pi} \displaystyle\int_{-1}^1 x^{2n} \sqrt{1 - x^2} \,\mathrm{d}x = \dfrac{1}{n+1}{2n \choose n}$.
- Ułamek łańcuchowy $C(z) = \cfrac{1}{1 - \cfrac{z}{1-\ldots}}$, z którego można wywnioskować, że $C(z) = [1-z C(z)]^{-1}$, oraz uogólnienie do macierzy Catalana (Aigner, s. 290–297).
- Diagramy cięciw (Aigner, od s. 337): $T_n(q) (1-q)^n = \sum_{i=0}^n (-1)^i \left[{2n \choose n-i} - {2n \choose n-i-1}\right] q^{{i+1 \choose 2}}$.
- Liczby Schrödera, Schrödera–Hipparchusa (por. liczby Delannoya), Motzkina, Narayany, Wedderburna–Etheringtona.
- Historia liczb Schrödera–Hipparchusa: Plutarch opisuje spór Chryzypa z Hipparchem o liczbę zdań złożonych, które można zbudować z dziesięciu zdań prostych; Chryzyp twierdził, że jest ich ponad milion, a Hipparch podał liczby $103\,049$ i $310\,952$. Pierwsza z nich jest dziesiątą małą liczbą Schrödera, stąd nazwa tych liczb.
- Macierz Hankela $n \times n$ o wyrazach $c_{i+j-2}$ ma wyznacznik 1.

%% Linki z LaTeXa: https://en.wikipedia.org/wiki/Schröder_number, https://en.wikipedia.org/wiki/Catalan_number, https://en.wikipedia.org/wiki/Schröder–Hipparchus_number, https://en.wikipedia.org/wiki/Delannoy_number, https://en.wikipedia.org/wiki/Motzkin_number, https://en.wikipedia.org/wiki/Wedderburn–Etherington_number. W LaTeXu przy diagramach cięciw było jeszcze niedokończone „t_{n,k} = strona 343 Aigner”. Wzór Touchard–Riordana sprawdzony dla n ≤ 4, wyznacznik Hankela jest znanym faktem z Wikipedii. %%
%% TODO (źródła): brakuje notatki w zrodla/ i wpisu w bibliografia.bib dla klucza stanley1999. %%
%% TODO (osoby): brakuje notatki w osoby/ dla eugene-catalan. %%
%% Z notatek autora (strony w stanie z 2025-02-16): https://en.wikipedia.org/wiki/History_of_combinatorics (część o najwcześniejszych zapisach: kłótnia Chryzypa z Hipparchem) oraz https://en.wikipedia.org/wiki/Schröder–Hipparchus_number; do zrobienia: liczby Motzkina i Narayany. Szczegóły sporu (Plutarch, liczby 103 049 i 310 952, identyfikacja z dziesiątą małą liczbą Schrödera dopiero w 1994 roku) sprawdzone w Wikipedii i w literaturze, ale wartości zależą od odczytu rękopisu (niektóre wydania mają 101 049 zamiast 103 049); do uzupełnienia o źródło. %%
