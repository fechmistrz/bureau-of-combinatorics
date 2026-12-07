# Liczby Catalana

**Liczby Catalana** $c_n$ opisują liczbę podziałów $(n+2)$-kąta wypukłego na trójkąty nieprzecinającymi się przekątnymi (Charalambides^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 229 ]); przyjmuje się $c_0 = 1$.
Początkowe wartości (dla $n \ge 1$) to $1, 2, 5, 14, 42, 132, 429, 1430, 4862, 16796$ ([A000108](https://oeis.org/A000108)).

Ponieważ [[eugene-catalan|Eugène Catalan]] odkrył w 1838 roku, że wyrazy tego ciągu opisują liczbę wyrażeń w nawiasach, dzisiaj nazywa się go właśnie ciągiem Catalana; tak zasugerował John Riordan w recenzji pracy Motzkina z 1948 roku ([MR24411](https://mathscinet.ams.org/mathscinet-getitem?mr=24411)).
Ale pierwszy opis w Europie podał Leonhard Euler w liście do Christiana Goldbacha z 1751 roku.
(Historia jest trochę bardziej zakręcona: Catalan używał nazwy **liczby Segnera**, bo ten w 1761 roku pracował ze wzorem rekurencyjnym $c_{n-2} = c_0c_{n-3} + c_1 c_{n-4} + \ldots + c_{n-3}c_0$).
%% Segner, J. A. "Enumeratio modorum quibus figurae planae rectilineae per diagonales dividuntur in triangula." _Novi Comment. Acad. Sci. Imp. Petropol._ **7**, 203-210, 1761. [https://www.math.ucla.edu/~pak/lectures/Cat/Segner1.pdf](https://www.math.ucla.edu/~pak/lectures/Cat/Segner1.pdf). %%

%% Usunięte zdanie o tym, że Catalan odkrył związek z nawiasami przy okazji wież Hanoi: nawiasy to rok 1838, wieże Hanoi – Lucas, 1883. Do sprawdzenia. %%

## Zależność rekurencyjna
Ciąg $c_n$ spełnia zależność rekurencyjną
$$
c_{n+1} = \sum_{k=0}^n c_k c_{n-k}
$$
z warunkiem początkowym $c_0 = 1$.
Ustalmy bowiem jeden bok $(n+3)$-kąta: w każdym podziale leży on w dokładnie jednym trójkącie, a ten trójkąt odcina z dwóch stron $(k+2)$-kąt i $(n-k+2)$-kąt dla pewnego $0 \le k \le n$ („dwukąt” ma jeden, pusty podział), które można już pociąć niezależnie.

Oznaczmy przez $C(z)$ funkcję tworzącą ciągu $c_n$. Spełnia ona równanie $C(z) = 1 + z C(z)^2$, więc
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
Wynika stąd również, że
$$
c_{n+1} = \frac{4n + 2}{n+2} c_n.
$$

## Inne wystąpienia
Skończony ciąg nawiasów otwierających `(` oraz zamykających `)` połączonych w pary tak, że nawiasy otwierające występują zawsze przed odpowiadającymi im nawiasami zamykającymi, nazywa się **słowem Dycka**.

- Słów Dycka długości $2n$ jest $c_n$.
- Pełnych drzew binarnych z $n + 1$ liśćmi jest $c_n$.
- Monotonicznych (biegnących w prawo lub do góry) ścieżek z dolnego lewego wierzchołka do górnego prawego w kwadracie $n \times n$ tak, by nie przekroczyć przekątnej, jest $c_n$. Takie ścieżki bez ograniczenia przekątnej zlicza zadanie w notatce o [[regula-bijekcji|regule bijekcji]].
- Permutacji zbioru $\{1, 2, \ldots, n\}$ bez trójwyrazowego podciągu rosnącego (czyli unikających wzorca $123$) jest $c_n$; to samo dotyczy każdego innego wzorca długości $3$.
- Nieprzecinających się podziałów zbioru $\{1, 2, \ldots, n\}$ (takich, że nie ma liczb $a < b < c < d$, gdzie $a, c$ leżą w jednym bloku, a $b, d$ w innym) jest $c_n$; w szczególności $c_n \le b_n$, gdzie $b_n$ to [[liczby-bella|liczba Bella]].
- Podziałów schodków wysokości $n$ (kolumny o wysokościach $n, n-1, \ldots, 1$) na $n$ prostokątów jest $c_n$. Przecięcie takiego podziału wzdłuż antyprzekątnej i pozostawienie samych krawędzi daje pełne drzewo binarne.

To tylko niektóre interpretacje; wiele więcej (łącznie sześćdziesiąt sześć) można znaleźć u Stanleya^[ [[stanley1999|Stanley (1999)]], ćwiczenie 6.19 ].
Patrz też Chen i Koh^[ [[chenkoh1992|Chen, Koh, Principles and techniques in combinatorics]], s. 93 ].

%% Charalambides, strona 196. Zadanie o ścieżkach było kontynuacją zadania chenkoh_205670489; ciąg dalszy: Aigner s. 300–305 (jest tam ścieżka Motzkina). Drzewa, ścieżki i triangulacje sprawdzone zliczaniem; także wzorce długości 3 (n ≤ 7), podziały nieprzecinające się (n ≤ 8), podziały na pary (n ≤ 6) i schodki (n ≤ 6). %%
%% TODO: sprawdzić Charalambides, Enumerative combinatorics, s. 100 (nawiasy). %%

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
Związek z liczbami Catalana: $d_n = (n+1) c_n$, czyli $D(z) = [z C(z)]'$.

## Liczby Lobba

**Liczby Lobba** stanowią uogólnienie liczb Catalana.
Liczba $l_{m,n}$ to liczba rozstawień $n+m$ otwartych oraz $n-m$ zamkniętych nawiasów tak, by otrzymany napis był początkiem jakiegoś słowa Dycka.
Dla $0 \le m \le n$ mamy
$$
l_{m,n} = \frac{2m+1}{m+n+1} {2n \choose m+n},
$$
w szczególności $l_{0,n} = c_n$.

%% https://en.wikipedia.org/wiki/Dyck_language. Wzór sprawdzony zliczaniem dla n ≤ 6. %%

## W przygotowaniu

- Aigner od s. 306, razem z ułamkami łańcuchowymi i macierzami Sheffera.
- Całkowa reprezentacja (Aigner, s. 289): $c_n = \dfrac{2^{2n+1}}{\pi} \displaystyle\int_{-1}^1 x^{2n} \sqrt{1 - x^2} \,\mathrm{d}x = \dfrac{1}{n+1}{2n \choose n}$.
- Ułamek łańcuchowy $C(z) = \cfrac{1}{1 - \cfrac{z}{1-\ldots}}$, z którego można wywnioskować, że $C(z) = [1-z C(z)]^{-1}$, oraz uogólnienie do macierzy Catalana (Aigner, s. 290–297).
- Diagramy cięciw (Aigner, od s. 337): $T_n(q) (1-q)^n = \sum_{i=0}^n (-1)^i \left[{2n \choose n-i} - {2n \choose n-i-1}\right] q^{{i+1 \choose 2}}$.
- Liczby [Schrödera](https://en.wikipedia.org/wiki/Schröder_number), [Schrödera–Hipparchusa](https://en.wikipedia.org/wiki/Schröder–Hipparchus_number) (por. [liczby Delannoya](https://en.wikipedia.org/wiki/Delannoy_number)), [Motzkina](https://en.wikipedia.org/wiki/Motzkin_number), Narayany, [Wedderburna–Etheringtona](https://en.wikipedia.org/wiki/Wedderburn–Etherington_number). 
- Historia liczb Schrödera–Hipparchusa: Plutarch opisuje spór Chryzypa z Hipparchem o liczbę zdań złożonych, które można zbudować z dziesięciu zdań prostych; Chryzyp twierdził, że jest ich ponad milion, a Hipparch podał liczby $103\,049$ i $310\,952$. Pierwsza z nich jest dziesiątą małą liczbą Schrödera, stąd nazwa tych liczb; zauważono to dopiero w 1994 roku. Wartości zależą od odczytu rękopisu (niektóre wydania mają $101\,049$ zamiast $103\,049$).
- Macierz Hankela $n \times n$ o wyrazach $c_{i+j-2}$ ma wyznacznik 1.

%% Linki: https://en.wikipedia.org/wiki/Catalan_number#Applications_in_combinatorics, https://en.wikipedia.org/wiki/History_of_combinatorics (część o najwcześniejszych zapisach: kłótnia Chryzypa z Hipparchem). W LaTeXu przy diagramach cięciw było jeszcze niedokończone „t_{n,k} = strona 343 Aigner”. Wzór Touchard–Riordana sprawdzony dla n ≤ 5, wyznacznik Hankela dla n ≤ 7, całka dla n ≤ 5. Źródło do sporu Chryzypa z Hipparchem: Stanley, Hipparchus, Plutarch, Schröder, and Hough, „American Mathematical Monthly” 104 (1997), s. 344–350. %%