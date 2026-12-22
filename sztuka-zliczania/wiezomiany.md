# Wieżomiany

**Problem wież** (ang. *problem of the rooks*) polega na zliczeniu sposobów rozstawienia $k$ nieatakujących się wież na danej szachownicy, czyli takich, w których żadne dwie wieże nie stoją w tym samym wierszu ani w tej samej kolumnie^[ [[riordan1978|Riordan (1978)]], s. 164–165 ].
Szachownicą jest tu dowolny układ pól ułożonych w wiersze i kolumny, jak plansze w notatce o [[permutacje-z-ograniczeniami|permutacjach z ograniczeniami pozycji]].
Każdy problem permutacji z ograniczeniami pozycji sprowadza się do problemu wież na szachownicy złożonej z pól zakazanych, czyli tych z krzyżykami.
Teorię wieżomianów zapoczątkowali Irving Kaplansky i John Riordan^[ Irving Kaplansky, John Riordan, *The problem of the rooks and its applications*, Duke Math. J. 13 (1946), s. 259–268; za [[riordan1978|Riordan (1978)]], bibliografia rozdziału 7, poz. 8 ].

## Wieżomian i wielomian trafień

Niech $r_k$ oznacza liczbę rozstawień $k$ nieatakujących się wież na szachownicy pól zakazanych, a $N_j$ liczbę permutacji $n$ różnych elementów, w których dokładnie $j$ elementów stoi na zakazanych pozycjach.
Wtedy^[ [[riordan1978|Riordan (1978)]], s. 165 ]
$$
N_n(t) = \sum_j N_j t^j = \sum_k r_k (n-k)! \, (t-1)^k. \tag{1}
$$

Dowód z [[zasada-wlaczen-i-wylaczen|zasady włączeń i wyłączeń]].
Każdemu polu zakazanemu odpowiada własność „element $j$ stoi na pozycji $i$”, więc własności jest tyle, ile krzyżyków.
Niektóre z nich się wykluczają: jeśli element $j$ stoi na pozycji $i$, to żaden inny element nie stoi na pozycji $i$, a element $j$ nie stoi na żadnej innej.
Zbiór $k$ własności da się więc spełnić jednocześnie dokładnie wtedy, gdy odpowiadające im pola tworzą rozstawienie $k$ nieatakujących się wież.
Takich zbiorów jest $r_k$, a dla każdego z nich pozostałe $n-k$ elementów można ustawić na $(n-k)!$ sposobów.
Suma $S_k$ liczb permutacji mających wybrane $k$ własności, wzięta po wszystkich wyborach, wynosi zatem $r_k (n-k)!$.
Permutację o dokładnie $j$ trafieniach liczy się w niej ${j \choose k}$ razy, czyli $S_k = \sum_j {j \choose k} N_j$, skąd
$$
N_n(t) = \sum_j N_j \big(1 + (t-1)\big)^j = \sum_k S_k (t-1)^k,
$$
co daje wzór (1).

Funkcję tworzącą
$$
R(x) = \sum_k r_k x^k \tag{2}
$$
Riordan nazywa **wieżomianem** (ang. *rook polynomial*) szachownicy, a $N_n(t)$ **wielomianem trafień** (ang. *hit polynomial*).
Trafienie to element permutacji stojący na zakazanej dla niego pozycji, więc wielomian trafień zlicza permutacje według liczby trafień.
W szczególności $N_n(0) = N_0$ to liczba permutacji, które spełniają wszystkie ograniczenia.

## Zapis symboliczny

Niech $E$ oznacza operator przesunięcia, $E f(n) = f(n+1)$, a $\Delta = E - 1$ operator różnicy (patrz [[rachunek-roznicowy|rachunek różnicowy]]).
Ponieważ $(n-k)! = E^{-k} n!$, wzór (1) można zapisać symbolicznie^[ [[riordan1978|Riordan (1978)]], s. 165–166 ]
$$
N_n(t) = R\big((t-1)E^{-1}\big) \, n!. \tag{3}
$$
Wygodniej jest jednak działać na $0!$ niż na $n!$.
Służy do tego **stowarzyszony wieżomian** (ang. *associated rook polynomial*)
$$
r(x) = \sum_k (-1)^k r_k x^{n-k} = x^n R(-x^{-1}), \tag{2a}
$$
dla którego
$$
N_n(t) = (1-t)^n \, r\big(E(1-t)^{-1}\big) \, 0!, \tag{3a}
$$
czyli każdą potęgę $x^j$ w $r(x)$ zastępuje się przez $j! \, (1-t)^{n-j}$.

Wzory (1), (3) i (3a) to **twierdzenie 1** Riordana, podstawa całego rozdziału i następnego: dla dowolnego problemu permutacji z ograniczeniami pozycji wieżomian szachownicy pól zakazanych albo stowarzyszony z nim wieżomian wyznacza wielomian trafień^[ [[riordan1978|Riordan (1978)]], s. 166 ].

## Momenty silniowe

Wieżomian jest w istocie funkcją tworzącą momentów silniowych liczby trafień^[ [[riordan1978|Riordan (1978)]], s. 166 ].
Niech $X$ oznacza liczbę trafień w losowej permutacji (wszystkie $n!$ permutacji są jednakowo prawdopodobne), $P_n(t) = N_n(t)/n!$ jej funkcję tworzącą prawdopodobieństwa, a $(m)_k = \mathbb{E}\big[X(X-1)\cdots(X-k+1)\big]$ jej $k$-ty moment silniowy.
Wtedy $N_n(t) = n! \, P_n(t) = n! \sum_k (m)_k (t-1)^k / k!$, a porównanie ze wzorem (1) daje
$$
r_k = {n \choose k} (m)_k.
$$
Symbolicznie $R(x) = \big(1 + (m)x\big)^n$ oraz $r(x) = \big(x - (m)\big)^n$, gdzie po rozwinięciu potęgę $(m)^k$ zastępuje się przez $(m)_k$.

Na przykład średnia liczba trafień to $(m)_1 = r_1/n$, czyli liczba pól zakazanych podzielona przez $n$.
Dla [[nieporzadki|nieporządków]] pól zakazanych jest $n$, więc średnio jest jedno trafienie, jak w zadaniu o [[nieporzadki#Punkty stałe losowej permutacji|punktach stałych losowej permutacji]].

## Pochodne i rekurencje

Stowarzyszony wieżomian pozwala wyrazić wielomiany trafień przez pochodne^[ [[riordan1978|Riordan (1978)]], s. 166 ].
Ponieważ $r(0) = (-1)^n r_n$, zachodzi
$$
(1-t)^{n-1} \, r'\big(E(1-t)^{-1}\big) \, 0! = \sum_{k=0}^{n-1} r_k (n-k)! \, (t-1)^k = N_n(t) - (1-t)^n r(0), \tag{4}
$$
a ogólniej, dla $k$-tej pochodnej $r^{(k)}(x)$,
$$
(1-t)^{n-k} \, r^{(k)}\big(E(1-t)^{-1}\big) \, 0! = N_n(t) - \sum_{j=0}^{k-1} (1-t)^{n-j} \, r^{(j)}(0). \tag{5}
$$

Dzięki temu każdą rekurencję dla stowarzyszonych wieżomianów $r(x) = r_n(x)$ i ich pochodnych można od razu przepisać na rekurencję dla wielomianów trafień^[ [[riordan1978|Riordan (1978)]], s. 167 ]; liczby $r_n^{(k)}(0)$ są tu stałymi.
Na przykład z zależności
$$
\sum_k a_k r_{n-k}(x) = \sum_k b_k r'_{n-k}(x),
$$
w której $a_k$ i $b_k$ są liczbami, wynika natychmiast
$$
\sum_k a_k (1-t)^k N_{n-k}(t) = \sum_k b_k (1-t)^{k+1} N_{n-k}(t) - (1-t)^{n+1} \sum_k b_k r_{n-k}(0).
$$
Zależności tego rodzaju dla liczb $N_{n-k}(0)$ podaje Yamamoto^[ K. Yamamoto, *Structure polynomial of Latin rectangles and its application to a combinatorial problem*, Mem. Fac. Sci. Kyusyu Univ., ser. A, 10 (1956), s. 1–13; za [[riordan1978|Riordan (1978)]], s. 167 i bibliografia rozdziału 7, poz. 15 ].

## Elementy jednakowe

Żaden z tych wzorów nie wymaga, by permutowane elementy były różne^[ [[riordan1978|Riordan (1978)]], s. 167 ].
Jednakowe elementy mają jednak te same zakazane pozycje, więc szachownica pól zakazanych składa się wtedy z prostokątnych bloków.
Z punktu widzenia szachownicy oznaczenia elementów nie mają znaczenia, a wielomian trafień dla elementów jednakowych różni się od wielomianu dla tyluż różnych elementów z tą samą szachownicą tylko stałym czynnikiem (iloczynem silni krotności elementów).

## Przykład: nieporządki

W problemie rencontres element $i$ nie może stać na pozycji $i$^[ [[riordan1978|Riordan (1978)]], przykład 1, s. 167 ].
Szachownica składa się z $n$ pól, z których żadne dwa nie leżą w tym samym wierszu ani w tej samej kolumnie, więc $r_k = {n \choose k}$, $R(x) = (1+x)^n$ i $r(x) = (x-1)^n$.
Wielomian trafień, który Riordan oznacza $D_n(t)$, zlicza permutacje według liczby punktów stałych.
Ze wzoru (3)
$$
D_n(t) = \big(1 + (t-1)E^{-1}\big)^n n! = (E - 1 + t)^n \, 0! = (\Delta + t)^n \, 0! = \sum_k {n \choose k} \Delta^{n-k} 0! \; t^k.
$$
Liczba $\Delta^k 0!$ to liczba [[nieporzadki|nieporządków]] $d_k$, więc permutacji zbioru $n$-elementowego o dokładnie $k$ punktach stałych jest ${n \choose k} d_{n-k}$; symbolicznie $D_n(t) = (d + t)^n$, gdzie $d^k$ zastępuje się przez $d_k$.

Wzór (4) daje rekurencję.
Ponieważ $r_n'(x) = n(x-1)^{n-1} = n \, r_{n-1}(x)$ oraz $r_n(0) = (-1)^n$, zachodzi
$$
D_n(t) = n D_{n-1}(t) + (t-1)^n.
$$
Dla $t = 0$ jest to rekurencja Eulera $d_n = n d_{n-1} + (-1)^n$ z notatki o [[nieporzadki#Rekurencja|nieporządkach]].

Wielomian trafień można też zapisać jako permanent^[ [[riordan1978|Riordan (1978)]], zadanie 3, s. 184 ].
Permanent macierzy kwadratowej $[a_{ij}]$ stopnia $n$ to suma $\sum a_{1 i_1} a_{2 i_2} \cdots a_{n i_n}$ po wszystkich permutacjach $i_1, i_2, \ldots, i_n$ liczb od $1$ do $n$, czyli wyznacznik bez zmian znaku.
Jeśli wpisać w macierz $t$ na polach zakazanych i $1$ na pozostałych, to składnik odpowiadający permutacji o $j$ trafieniach wynosi $t^j$, więc permanent jest wielomianem trafień.
Dla nieporządków $t$ stoi na przekątnej, na przykład
$$
D_2(t) = \operatorname{per} \begin{bmatrix} t & 1 \\ 1 & t \end{bmatrix} = 1 + t^2, \qquad
D_3(t) = \operatorname{per} \begin{bmatrix} t & 1 & 1 \\ 1 & t & 1 \\ 1 & 1 & t \end{bmatrix} = t D_2(t) + 2(1+t) = 2 + 3t + t^3.
$$
Rozwinięcie permanentu względem pierwszego wiersza daje rekurencje
$$
D_n(t) = t D_{n-1}(t) + (n-1) f_{n-1}(t), \qquad f_{n-1}(t) = D_{n-2}(t) + (n-2) f_{n-2}(t),
$$
gdzie $f_k(t)$ to permanent macierzy stopnia $k$, która różni się od macierzy dla $D_k(t)$ tylko jedynką zamiast $t$ w lewym górnym rogu; jest to wielomian trafień $D_k(t, 1)$ z następnego przykładu.

## Przykład: niepełne nieporządki

Niech teraz ograniczenie z problemu rencontres dotyczy tylko $m$ spośród $n$ elementów, a pozostałe będą dowolne^[ [[riordan1978|Riordan (1978)]], przykład 2, s. 167–168 ].
Szachownica ma $m$ pól w różnych wierszach i kolumnach, więc $R(x) = (1+x)^m$, a stowarzyszony wieżomian to
$$
r_n(x, n-m) = x^{n-m} (x-1)^m.
$$
Dla $m = n$ jest to wielomian $(x-1)^n$ z poprzedniego przykładu, stąd oznaczenie.
Wielomian trafień $D_n(t, n-m)$ wynosi z twierdzenia 1
$$
\begin{aligned}
D_n(t, n-m) &= \sum_k {m \choose k} (n-k)! \, (t-1)^k = (\Delta + t)^m (n-m)! \\
&= E^{n-m} (E - 1 + t)^m \, 0! = (\Delta + 1)^{n-m} (\Delta + t)^m \, 0! \\
&= (d+1)^{n-m} (d+t)^m.
\end{aligned}
$$
Rozpisanie $\Delta + t = E + (t-1)$ w postaci $(\Delta + t)^m (n-m)!$ daje rekurencję
$$
D_n(t, n-m) = D_n(t, n-m+1) + (t-1) D_{n-1}(t, n-m).
$$
Z kolei dla $n > m$ jest $r_n(0, n-m) = 0$ i
$$
r_n'(x, n-m) = (n-m) \, r_{n-1}(x, n-1-m) + m \, r_{n-1}(x, n-m),
$$
więc ze wzoru (4)
$$
D_n(t, n-m) = (n-m) D_{n-1}(t, n-1-m) + m D_{n-1}(t, n-m) \qquad (n > m).
$$

Pierwsze wielomiany trafień $D_n(t, n-m)$ to:

| | $n = 1$ | $n = 2$ | $n = 3$ |
|---|---|---|---|
| $n - m = 0$ | $t$ | $1 + t^2$ | $2 + 3t + t^3$ |
| $n - m = 1$ | $1$ | $1 + t$ | $3 + 2t + t^2$ |
| $n - m = 2$ | | $2$ | $4 + 2t$ |
| $n - m = 3$ | | | $6$ |

Różniczkowanie względem $t$ daje^[ [[riordan1978|Riordan (1978)]], zadanie 14, s. 190–191 ]
$$
D_n'(t, n-m) = m D_{n-1}(t, n-m),
$$
więc poprzednią rekurencję można zapisać jako $D_n(t, n-m) = (n-m) D_{n-1}(t, n-1-m) + D_n'(t, n-m)$.
Dla $m < n$ zachodzą też rekurencje
$$
\begin{aligned}
D_n(t, n-m) &= n D_{n-1}(t, n-1-m) + (1-t) D_{n-1}'(t, n-1-m) \\
&= n D_{n-1}(t, n-1-m) + m(1-t) D_{n-2}(t, n-1-m).
\end{aligned}
$$

%% Sprawdzone numerycznie: wzory (1), (2a), (3a), r_k = C(n, k)·(m)_k oraz (4) i (5) dla wszystkich k na 60 losowych szachownicach z n ≤ 6; Δ^k 0! = d_k dla k ≤ 8; D_n(t) = Σ C(n, k) d_(n−k) t^k i rekurencja D_n(t) = n D_(n−1)(t) + (t − 1)^n dla n ≤ 7; w przykładzie 2 wszystkie postacie D_n(t, n − m), obie rekurencje i tabela dla n ≤ 6; stały czynnik dla elementów jednakowych na przykładzie z krotnościami 2, 3, 1 (czynnik 2!·3!·1! = 12). Błędów nie znaleziono. %%
%% Dopisane (nie ma ich u Riordana): rachunek S_k = Σ C(j, k) N_j (Riordan powołuje się na wzór (3.5a) z rozdziału 3), uwaga o N_n(0), wyjaśnienie (3a) przez x^j ↦ j!(1 − t)^(n−j), średnia liczba trafień r_1/n z odwołaniem do nieporzadki.md, postać stałego czynnika dla elementów jednakowych, wniosek o permutacjach z k punktami stałymi i rekurencja Eulera dla t = 0. Riordan pisze D_k = Δ^k 0! („displacement numbers” z rozdziału 3); tu d_k, jak w nieporzadki.md, a D_n(t) zostaje dla wielomianu trafień. Odwołania Riordana do rozdziału 3: wzór (3.5) przy momentach silniowych, (3.15) jako sprawdzenie NS_k = C(n, k)(n − k)!, (3.18) dla D_n(t) = (D + t)^n i (3.20) dla rekurencji. %%
%% Odsyłacze do Kaplansky'ego i Riordana (1946) oraz do Yamamoto podane za bibliografią rozdziału 7 u Riordana, nie sprawdzone w oryginałach. %%
%% Terminologia: rook polynomial – wieżomian; hit polynomial – wielomian trafień; associated rook polynomial – stowarzyszony wieżomian; incomplete rencontres – niepełne nieporządki. Riordan pisze o polach „disjunct”, czyli takich, z których żadne dwa nie leżą w jednym wierszu ani kolumnie. %%

## Własności wieżomianów

### Szachownice rozłączne

Jeśli szachownica $C$ składa się z dwóch rozłącznych części $C_1$ i $C_2$, to znaczy żadne pole $C_1$ nie leży w tym samym wierszu ani w tej samej kolumnie co pole $C_2$, to^[ [[riordan1978|Riordan (1978)]], s. 168 ]
$$
R(x, C) = R(x, C_1) \, R(x, C_2), \tag{6}
$$
bo wieże na obu częściach stawia się niezależnie.
Ten wzór był już ukryty w obu przykładach powyżej: szachownica problemu rencontres składa się z $n$ takich rozłącznych pól, a każde z nich ma wieżomian $1 + x$.
Podstawowe są zatem wieżomiany szachownic spójnych, czyli takich, których nie da się podzielić na dwie rozłączne części.

### Rozkład względem pola

Rozstawienia wież na dowolnej szachownicy $C$ dzielą się na te, w których na wybranym polu stoi wieża, i na pozostałe^[ [[riordan1978|Riordan (1978)]], s. 168–169 ].
Jeśli wieża stoi na wybranym polu, to w jego wierszu i kolumnie nie ma innych wież, więc pozostałe wieże stoją na szachownicy $C_i$, która powstaje z $C$ przez usunięcie tego wiersza i tej kolumny ($i$ od włączenia pola, ang. *inclusion*).
W przeciwnym razie usuwa się tylko samo pole i dostaje szachownicę $C_e$ ($e$ od wyłączenia, ang. *exclusion*).
Stąd $r_k(C) = r_{k-1}(C_i) + r_k(C_e)$, czyli
$$
R(x, C) = x R(x, C_i) + R(x, C_e). \tag{7}
$$

Riordan oznacza wieżomian szachownicy, zamykając ją w nawiasach kwadratowych^[ [[riordan1978|Riordan (1978)]], przykład 3, s. 169 ].
Rozkład szachownicy trójkątnej względem pola w pierwszym wierszu i pierwszej kolumnie daje szachownicę $C_i$ złożoną z jednego pola i szachownicę $C_e$ złożoną z dwóch pól w jednej kolumnie, więc
$$
\begin{bmatrix} \times & \times \\ & \times \end{bmatrix} = \begin{bmatrix} \times \\ \times \end{bmatrix} + x \begin{bmatrix} \times \end{bmatrix} = (1 + 2x) + x(1 + x) = 1 + 3x + x^2.
$$
Tak samo
$$
\begin{bmatrix} \times & \times & \\ & \times & \times \end{bmatrix} = \begin{bmatrix} \times & \\ \times & \times \end{bmatrix} + x \begin{bmatrix} \times & \times \end{bmatrix} = 1 + 3x + x^2 + x(1 + 2x) = 1 + 4x + 3x^2;
$$
pierwsza szachownica po prawej to odbita szachownica trójkątna z poprzedniego rachunku, więc jej wieżomian już znamy.

Przykłady te sugerują dwie rzeczy.
Po pierwsze, rozkład pozwala wyznaczać wieżomiany rekurencyjnie.
Po drugie, mając bibliotekę klas znanych wieżomianów, często wystarczy jeden krok rozkładu, by wyznaczyć wieżomian danej szachownicy.

### Rozkład względem kilku pól

Jeśli szachownice powstałe w rozkładzie nie mają znanych wieżomianów, rozkład można powtarzać dowolnie wiele razy, wybierając w każdej z powstałych szachownic dowolne pole, aż dojdzie się do szachownic o znanych wieżomianach^[ [[riordan1978|Riordan (1978)]], s. 169–170 ].
Można też od razu rozłożyć szachownicę względem kilku ustalonych pól; to tak, jakby w każdej szachownicy pośredniej wybierać te same pola.
Dla pól o numerach $1, 2, \ldots$ zapisuje się to symbolicznie
$$
R = R\big[(e_1 + x i_1)(e_2 + x i_2) \cdots\big]. \tag{8}
$$
Wymnożony iloczyn symboli oznacza szachownicę, w której usunięto pola $j$ ze znakiem $e_j$ oraz wiersze i kolumny pól $j$ ze znakiem $i_j$; zmiennej $x$ wieżomianu nie zapisuje się.
Na przykład $R(e_1 + x i_1) = R(e_1) + x R(i_1)$ to skrócony zapis wzoru (7), a
$$
R\big[(e_1 + x i_1)(e_2 + x i_2)\big] = R(e_1 e_2) + x R(e_1 i_2) + x R(e_2 i_1) + x^2 R(i_1 i_2)
$$
opisuje podział rozstawień wież na te bez wież na polach 1 i 2, z wieżą tylko na polu 2, z wieżą tylko na polu 1 i z wieżami na obu polach (jeśli pola 1 i 2 leżą w jednym wierszu albo w jednej kolumnie, ostatni składnik jest zerem).
Rozkład względem $n$ pól ma $2^n$ składników, które wyczerpują wszystkie możliwości.

Jeśli wszystkie pola rozkładu leżą w jednym wierszu albo w jednej kolumnie, nie można włączyć dwóch z nich naraz i wzór (8) upraszcza się do
$$
R = R(e_1 e_2 \cdots) + x \big[ R(i_1 e_2 e_3 \cdots) + R(e_1 i_2 e_3 \cdots) + R(e_1 e_2 i_3 \cdots) + \ldots \big]. \tag{8a}
$$
W nawiasie kwadratowym jest tyle składników, ile pól rozkładu, i każdy zawiera dokładnie jeden symbol włączenia.

%% Sprawdzone numerycznie: (6) na 40 losowych parach rozłącznych szachownic 3 × 3; (7) na 80 losowych szachownicach 4 × 5 z losowym polem; (8) dla 2–4 losowych pól na 60 szachownicach 4 × 4 (składniki z polami, których nie da się włączyć razem, są zerami); (8a) dla całego wiersza na 40 szachownicach 4 × 5; wszystkie wartości z przykładu 3. Błędów nie znaleziono. %%
%% Dopisane (nie ma ich u Riordana): uzasadnienie (6), uwaga o zerowym składniku R(i_1 i_2), wieżomiany C_i i C_e w pierwszym rachunku przykładu 3 oraz spostrzeżenie, że w drugim rachunku szachownica C_e to odbita szachownica trójkątna. Riordan nazywa zapis (8) symbolicznym „jak wzór (3.1a)” z rozdziału 3 i nie definiuje szachownicy spójnej; tu: takiej, której nie da się podzielić na dwie rozłączne części. %%

## Szachownice prostokątne

Niech $R_{m,n}(x)$ oznacza wieżomian prostokąta o $m$ wierszach i $n$ kolumnach^[ [[riordan1978|Riordan (1978)]], s. 170 ].
Rozkład (8a) względem wszystkich $n$ pól jednego wiersza daje
$$
R_{m,n}(x) = R_{m-1,n}(x) + xn R_{m-1,n-1}(x), \tag{9}
$$
bo $R(e_1 e_2 \cdots e_n)$ to prostokąt bez jednego wiersza, a każdy ze składników $R(e_1 \cdots e_{j-1} i_j e_{j+1} \cdots e_n)$ to prostokąt bez jednego wiersza i jednej kolumny.
Tak samo, albo z symetrii,
$$
R_{m,n}(x) = R_{m,n-1}(x) + xm R_{m-1,n-1}(x). \tag{9a}
$$

Oczywiście $R_{1,n}(x) = 1 + nx$, a ze wzoru (9)
$$
\begin{aligned}
R_{2,n}(x) &= 1 + 2nx + n(n-1)x^2, \\
R_{3,n}(x) &= 1 + 3nx + 3n(n-1)x^2 + n(n-1)(n-2)x^3.
\end{aligned}
$$
To sugeruje, że dla $m \le n$
$$
R_{m,n}(x) = 1 + mnx + {m \choose 2} n^{\underline{2}} x^2 + \ldots + {m \choose k} n^{\underline{k}} x^k + \ldots + n^{\underline{m}} x^m, \tag{10}
$$
gdzie $n^{\underline{k}} = n(n-1) \cdots (n-k+1)$ to [[potegi-kroczace|potęga ubywająca]].
Dowodzi się tego indukcją względem $m$ ze wzoru (9).
Prościej jednak rozumować wprost: $k$ nieatakujących się wież zajmuje $k$ wierszy i $k$ kolumn, czyli stoi na pewnej szachownicy $k \times k$, na której można je rozstawić na $k!$ sposobów, a taką szachownicę wybiera się na ${m \choose k}{n \choose k}$ sposobów (wiersze i kolumny).
Stąd
$$
r_k = k! {m \choose k} {n \choose k} = {m \choose k} n^{\underline{k}}.
$$
To wyrażenie jest symetryczne względem $m$ i $n$, więc $R_{m,n} = R_{n,m}$, a założenie $m \le n$ potrzebne jest tylko po to, by ostatnim wyrazem we wzorze (10) było $n^{\underline{m}} x^m$.

### Wielomiany Laguerre'a

Wieżomiany prostokątów można też wyrazić przez wielomiany Laguerre'a^[ [[riordan1978|Riordan (1978)]], s. 171; Riordan podaje definicję za: A. Erdélyi i in., *Higher Transcendental Functions*, t. 2, Nowy Jork 1953, s. 188 ], określone wzorem
$$
n! \, L_n^{(\alpha)}(x) = e^x x^{-\alpha} \frac{d^n}{dx^n} \big( e^{-x} x^{n+\alpha} \big),
$$
czyli $L_0^{(\alpha)}(x) = 1$, $L_1^{(\alpha)}(x) = \alpha + 1 - x$ i ogólnie
$$
L_n^{(\alpha)}(x) = \sum_{k=0}^n {n + \alpha \choose n - k} \frac{(-x)^k}{k!}.
$$
Stąd dla całkowitych $\alpha \ge -n$
$$
R_{n,n+\alpha}(x) = n! \, x^n L_n^{(\alpha)}(-x^{-1}). \tag{11}
$$

### Wielomian trafień prostokąta

Jeśli pola zakazane dla permutacji $n$ elementów tworzą prostokąt $m \times n$ (a więc $m \le n$), to ze wzoru (1)
$$
N_n(t) = \sum_j N_{n,j} t^j = \sum_k {m \choose k} {n \choose k} k! \, (n-k)! \, (t-1)^k = n! \, t^m. \tag{12}
$$
Każda permutacja ma więc dokładnie $m$ elementów na zakazanych pozycjach, co zresztą widać od razu: każda z $m$ pozycji (wierszy) jest zakazana dla wszystkich elementów.

Wzór (12) sprawia, że wieżomiany prostokątów zajmują w teorii permutacji z ograniczeniami pozycji centralne miejsce^[ [[riordan1978|Riordan (1978)]], s. 171 ].
Niech $R(x)$ będzie wieżomianem dowolnej szachownicy pól zakazanych dla permutacji $n$ elementów, a $A_n(t) = \sum_j A_{n,j} t^j$ odpowiadającym mu wielomianem trafień.
Ze wzoru (3) $A_n(t) = R\big((t-1)E^{-1}\big) \, n!$, a ze wzoru (12) $n! \, t^j = R_{n,j}\big((t-1)E^{-1}\big) \, n!$, więc
$$
n! \, R\big((t-1)E^{-1}\big) \, n! = \sum_j A_{n,j} R_{n,j}\big((t-1)E^{-1}\big) \, n!,
$$
co jest równoważne równości
$$
n! \, R(x) = \sum_j A_{n,j} R_{n,j}(x), \tag{13}
$$
bo podstawienie $x^k \mapsto (n-k)! \, (t-1)^k$ jest różnowartościowe.
Współczynnik przy $x^k$ w $R_{n,j}(x)$ to ${j \choose k} n^{\underline{k}}$, więc po porównaniu współczynników wzór (13) okazuje się inaczej zapisaną równością $r_k (n-k)! = \sum_j {j \choose k} A_{n,j}$ z dowodu wzoru (1).
Riordan stosuje go do wyprowadzania rekurencji i „ciekawych tożsamości”; wieżomiany prostokątów przydają się też w [[dopasowywanie-kart|dopasowywaniu kart]].

### Przykład: nieporządki raz jeszcze

W problemie rencontres $R(x) = (1+x)^n$, a wielomian trafień to $D_n(t) = (d+t)^n$, czyli $A_{n,j} = {n \choose j} d_{n-j}$^[ [[riordan1978|Riordan (1978)]], przykład 4, s. 172 ].
Wzór (13) daje „ciekawą tożsamość”
$$
n! \, (1+x)^n = \sum_j {n \choose j} d_{n-j} R_{n,j}(x),
$$
na przykład
$$
\begin{aligned}
2(1+x)^2 &= R_{2,0} + R_{2,2} = 1 + (1 + 4x + 2x^2), \\
6(1+x)^3 &= 2R_{3,0} + 3R_{3,1} + R_{3,3} = 2 + 3(1 + 3x) + (1 + 9x + 18x^2 + 6x^3).
\end{aligned}
$$

Różniczkowanie tej tożsamości, w której $\frac{d}{dx}(1+x)^n = n(1+x)^{n-1}$, daje^[ [[riordan1978|Riordan (1978)]], przykład 5, s. 172–173 ]
$$
\sum_m {n \choose m} d_{n-m} \frac{d}{dx} R_{n,m}(x) = n^2 \sum_m {n-1 \choose m} d_{n-1-m} R_{n-1,m}(x),
$$
skąd $\frac{d}{dx} R_{n,m}(x) = nm R_{n-1,m-1}(x)$; ten wzór wynika zresztą od razu z (10).

Symbolicznie tożsamość z przykładu ma postać
$$
n! \, (1+x)^n = (d + R_{n,\cdot})^n,
$$
gdzie po rozwinięciu $d^k$ zastępuje się przez $d_k$, a $R_{n,\cdot}^k$ przez $R_{n,k}(x)$.
Ponieważ $R_{n,k}(0) = 1$, podstawienie $x = 0$ daje znaną z rozdziału 3 równość $n! = (d+1)^n$, czyli $n! = \sum_k {n \choose k} d_k$ (patrz [[nieporzadki#Funkcja tworząca|funkcja tworząca nieporządków]]).
Zapis $n! \, (1+x)^n = (d + 1 + R_{n,\cdot} - 1)^n$ daje z kolei
$$
\sum_m {n \choose m} n! \, x^m = \sum_m {n \choose m} (n-m)! \, (R_{n,\cdot} - 1)^m,
$$
co sugeruje, że $n^{\underline{m}} x^m = (R_{n,\cdot} - 1)^m$, na przykład
$$
\begin{aligned}
nx &= R_{n,1} - R_{n,0}, \\
n(n-1)x^2 &= R_{n,2} - 2R_{n,1} + R_{n,0}.
\end{aligned}
$$
Dowód przez indukcję względem $m$: rozbicie ${m+1 \choose k} = {m \choose k} + {m \choose k-1}$ i wzór (9a) w postaci $R_{n,m+1-k} = R_{n,m-k} + nx R_{n-1,m-k}$ dają
$$
(R_{n,\cdot} - 1)^{m+1} = \sum_k {m+1 \choose k} (-1)^k R_{n,m+1-k} = nx \sum_k {m \choose k} (-1)^k R_{n-1,m-k} = nx (R_{n-1,\cdot} - 1)^m,
$$
bo pozostałe składniki się redukują.
Równości
$$
n^{\underline{m}} x^m = (R_{n,\cdot} - 1)^m, \qquad R_{n,m}(x) = \big(1 + (n)x\big)^m \qquad (m \le n),
$$
gdzie w drugiej $(n)^k$ zastępuje się przez $n^{\underline{k}}$, są wzajemnie odwrotne; druga to inna postać wzoru (10).

### Rekurencja dla liczb rencontres

Niech, jak w rozdziale 3, $D_{n,m} = {n \choose m} d_{n-m}$ oznacza liczbę permutacji zbioru $n$-elementowego o dokładnie $m$ punktach stałych^[ [[riordan1978|Riordan (1978)]], przykład 5(c), s. 173 ].
Równość $n! \, (1+x)^n = n(1+x) \big[(n-1)! \, (1+x)^{n-1}\big]$ prowadzi do rekurencji dla liczb $D_{n,m}$, jeśli $n(1+x) R_{n-1,m}$ da się wyrazić przez wieżomiany prostokątów, w których jeden wymiar jest równy $n$.
Potrzebne zależności wynikają z (9) i (9a):
$$
R_{n,m+1} - R_{n,m} = nx R_{n-1,m}, \qquad (n-m) R_{n,m} + m R_{n,m-1} = n R_{n-1,m},
$$
więc
$$
R_{n,m+1} + (n-m-1) R_{n,m} + m R_{n,m-1} = n(1+x) R_{n-1,m}
$$
i
$$
\sum_m D_{n,m} R_{n,m} = \sum_m D_{n-1,m} \big[ R_{n,m+1} + (n-m-1) R_{n,m} + m R_{n,m-1} \big].
$$
Wielomiany $R_{n,0}, R_{n,1}, \ldots, R_{n,n}$ mają różne stopnie, więc można porównać przy nich współczynniki:
$$
D_{n,m} = D_{n-1,m-1} + (n-m-1) D_{n-1,m} + (m+1) D_{n-1,m+1}.
$$
Dla $m = 0$ jest to
$$
D_{n,0} = (n-1) D_{n-1,0} + D_{n-1,1} = (n-1) (D_{n-1,0} + D_{n-2,0}),
$$
czyli rekurencja Eulera $d_n = (n-1)(d_{n-1} + d_{n-2})$ z notatki o [[nieporzadki#Rekurencja|nieporządkach]].
Dla wielomianu $D_n(t) = \sum_m D_{n,m} t^m$ rekurencja daje
$$
D_n(t) = (n - 1 + t) D_{n-1}(t) + (1-t) D'_{n-1}(t),
$$
co zgadza się z [[#Przykład: nieporządki|wcześniejszą rekurencją]] $D_n(t) = n D_{n-1}(t) + (t-1)^n$, o ile $D'_n(t) = n D_{n-1}(t)$; to zaś wynika od razu z $D_n(t) = (d+t)^n$.

### Operatory przesunięcia wskaźników

Zależności między wieżomianami prostokątów z przykładu 5 porządkują operatory $E_n$ i $E_m$, określone wzorami^[ [[riordan1978|Riordan (1978)]], s. 173–174 ]
$$
E_n R_{n,m}(x) = R_{n+1,m}(x), \qquad E_m R_{n,m}(x) = R_{n,m+1}(x).
$$
Działają one tylko na wskaźniki, są od siebie niezależne i przemienne.
Rekurencje (9) i (9a) są równoważne równościom
$$
\begin{aligned}
\big[E_m E_n - E_n - (n+1)x\big] R_{n,m} &= 0, \\
\big[E_m E_n - E_m - (m+1)x\big] R_{n,m} &= 0,
\end{aligned} \tag{14}
$$
a ponieważ $R_{n,m} = R_{m,n}$, obie postaci to w istocie to samo.
Pierwszą można zapisać jako $(E_m - 1) R_{n,m} = nx R_{n-1,m}$, skąd $(E_m - 1)^2 R_{n,m} = nx (E_m - 1) R_{n-1,m} = n(n-1)x^2 R_{n-2,m}$ i ogólnie
$$
(E_m - 1)^k R_{n,m} = n^{\underline{k}} x^k R_{n-k,m}. \tag{15}
$$
To nieco ogólniejsza postać równości $n^{\underline{m}} x^m = (R_{n,\cdot} - 1)^m = (E_m - 1)^m R_{n,0}$ z przykładu 5.

Połączenie obu równości (14) daje zależność użytą w przykładzie 5(c):
$$
\big[(n-m) E_m E_n + m E_n - n E_m\big] R_{m-1,n-1} = 0, \tag{16}
$$
czyli $\big[n - m + m E_m^{-1} - n E_n^{-1}\big] R_{m,n} = 0$.
Stąd $\big[n - m + m E_m^{-1}\big] R_{m,n} = n E_n^{-1} R_{m,n}$, dalej
$$
\big[(n-m)(n-m-1) + 2m(n-m) E_m^{-1} + m(m-1) E_m^{-2}\big] R_{m,n} = n(n-1) E_n^{-2} R_{m,n}
$$
i ogólnie
$$
\left[ \sum_j {k \choose j} (n-m)^{\underline{k-j}} \, m^{\underline{j}} \, E_m^{-j} \right] R_{m,n} = n^{\underline{k}} E_n^{-k} R_{m,n}, \tag{17}
$$
czyli symbolicznie $\big[(n-m) + (m) E_m^{-1}\big]^k R_{m,n} = n^{\underline{k}} E_n^{-k} R_{m,n}$, gdzie $(n-m)^k$ zastępuje się przez $(n-m)^{\underline{k}}$, a $(m)^k$ przez $m^{\underline{k}}$.

### Funkcje tworzące

Wreszcie^[ [[riordan1978|Riordan (1978)]], s. 174 ]
$$
\sum_m R_{m,n}(x) \frac{t^m}{m!} = (1 + xt)^n e^t, \tag{18}
$$
$$
\sum_m \sum_n R_{m,n}(x) \frac{t^m u^n}{m! \, n!} = e^{t + u + xtu}. \tag{19}
$$

### Kwadraty

Wieżomian kwadratu o boku $n$ oznacza się $S_n(x) = R_{n,n}(x)$; pierwsze z nich to^[ [[riordan1978|Riordan (1978)]], zadanie 1, s. 184 ]
$$
S_1 = 1 + x, \quad S_2 = 1 + 4x + 2x^2, \quad S_3 = 1 + 9x + 18x^2 + 6x^3, \quad S_4 = 1 + 16x + 72x^2 + 96x^3 + 24x^4.
$$
Spełniają one rekurencje
$$
S_{n+1}(x) = [1 + (2n+1)x] S_n(x) - n^2 x^2 S_{n-1}(x), \qquad S_n'(x) = n^2 S_{n-1}(x) \quad (n > 0),
$$
a ich wykładnicza funkcja tworząca to
$$
\sum_n S_n(x) \frac{t^n}{n!} = \frac{1}{1 - xt} \exp \frac{t}{1 - xt}.
$$

%% Sprawdzone numerycznie: (10) zliczaniem dla m, n ≤ 4 i symetria R_(m,n) = R_(n,m); (9), (9a), R_(2,n), R_(3,n) dla m, n ≤ 7; definicja (wzór Rodriguesa) i jawna postać wielomianów Laguerre'a oraz (11) dla n ≤ 6 i −n ≤ α ≤ 4; (12) dla n ≤ 6; (13) na 40 losowych szachownicach z n ≤ 6; przykład 4 dla n ≤ 8 (z obu rachunkami); 5(a), 5(b) (z n! = Σ C(n, k) d_k) i 5(c) (obie zależności, rekurencja dla D_(n,m) dla n ≤ 10, wzór na D_n(t) i D'_n(t) = n D_(n−1)(t)); (14)–(17) dla małych n, m, k; (18) i (19) przez rozwinięcie w szereg. Błędów nie znaleziono. %%
%% Dopisane (nie ma ich u Riordana): uwaga o symetrii R_(m,n) = R_(n,m) i o tym, że założenie m ≤ n dotyczy tylko postaci ostatniego wyrazu; uzasadnienie (12) „widać od razu”; różnowartościowość podstawienia jako uzasadnienie „równoważności” w (13) i odczytanie (13) jako r_k (n − k)! = Σ C(j, k) A_(n,j); porównanie współczynników przy R_(n,m) uzasadnione różnymi stopniami; „bo pozostałe składniki się redukują” w dowodzie indukcyjnym; uzasadnienie D'_n(t) = n D_(n−1)(t). U Riordana „dla całkowitych α”; tu α ≥ −n, żeby prostokąt n × (n + α) istniał (sprawdzone też dla ujemnych α). %%
%% Oznaczenia: Riordan pisze (n)_k na potęgę ubywającą; tu n^(k) z podkreśleniem, jak w potegi-kroczace.md. Riordan pisze D_k zamiast d_k i L_n^α zamiast L_n^(α). We wzorze (16) Riordan ma R_(m−1,n−1); operatory E_m i E_n działają na wskaźnik o danej nazwie niezależnie od jego miejsca, a R_(m,n) = R_(n,m), więc to to samo co R_(n−1,m−1). Odwołania do rozdziału 3: rekurencja Eulera to wzór (3.24), a D'_n(t) = n D_(n−1)(t) to wzór (3.19); Riordan zaznacza, że zgodność z wynikiem zadania 3.6 wymaga tej równości. %%

## Dopełnienia

**Dopełnieniem** szachownicy w większej szachownicy, która ją zawiera, nazywa się szachownicę złożoną ze wszystkich pól, które do danej nie należą^[ [[riordan1978|Riordan (1978)]], s. 178 ].
Na przykład te dwie szachownice dopełniają się w kwadracie o boku $3$:

```
×                ×  ×
   ×          ×     ×
      ×       ×  ×
```

Niech $Q(x)$ i $R(x)$ będą wieżomianami szachownic, które dopełniają się w prostokącie $m \times n$.
Wtedy^[ [[riordan1978|Riordan (1978)]], s. 179 ]
$$
Q(x) = \sum_k r_k (-x)^k R_{m-k,n-k}(x) = R(-xf) \, R_{m,n}(x), \qquad f^k R_{m,n}(x) = R_{m-k,n-k}(x). \tag{22}
$$
Wzór (22) wynika wprost z [[zasada-wlaczen-i-wylaczen|zasady włączeń i wyłączeń]] zastosowanej do wielomianów zamiast do liczb.
Rozstawienia wież na dopełnieniu to te rozstawienia wież na całym prostokącie (o wieżomianie $R_{m,n}(x)$), w których żadna wieża nie stoi na polu szachownicy o wieżomianie $R(x)$.
Rozstawieniom z wieżami na $k$ ustalonych, wzajemnie się nieatakujących polach tej szachownicy (i być może na innych polach prostokąta) odpowiada wieżomian $x^k R_{m-k,n-k}(x)$, a takich zbiorów pól jest $r_k$; stąd ogólny wyraz wzoru (22).

Szachownica złożona z przekątnej kwadratu o boku $3$ (po lewej powyżej) ma wieżomian $(1+x)^3$^[ [[riordan1978|Riordan (1978)]], przykład 8, s. 179 ].
Jeśli $S_n(x) = R_{n,n}(x)$ oznacza wieżomian kwadratu o boku $n$, to wieżomian jej dopełnienia wynosi
$$
\begin{aligned}
Q(x) &= S_3(x) - 3x S_2(x) + 3x^2 S_1(x) - x^3 S_0(x) \\
&= 1 + 9x + 18x^2 + 6x^3 - 3x(1 + 4x + 2x^2) + 3x^2(1 + x) - x^3 \\
&= 1 + 6x + 9x^2 + 2x^3.
\end{aligned}
$$
Dopełnienie to jest, z dokładnością do przestawienia kolumn, szachownicą [[permutacje-z-ograniczeniami#Problem ménage|zredukowanego problemu ménage]] dla $n = 3$.
Odwrotnie,
$$
R(x) = (1+x)^3 = S_3 - 6x S_2 + 9x^2 S_1 - 2x^3.
$$

Dopełnienie wygodnie jest czasem wyznaczać etapami albo rekurencyjnie.
Jeśli
$$
R(x) = R_0(x) + x R_1(x) + \ldots + x^j R_j(x) + \ldots,
$$
to dopełnieniem w prostokącie $m \times n$ jest
$$
Q(x) = Q_0(x) - x Q_1(x) + \ldots + (-x)^j Q_j(x) + \ldots, \tag{23}
$$
gdzie $Q_j(x)$ to dopełnienie $R_j(x)$ w prostokącie $(m-j) \times (n-j)$.
Na przykład [[#Rozkład względem pola|rozkład względem pola]] $R(x, C) = R(x, C_e) + x R(x, C_i)$ daje $Q = Q_e - x Q_i$, gdzie $Q_e$ to wieżomian dopełnienia $C_e$ w prostokącie $m \times n$, a $Q_i$ wieżomian dopełnienia $C_i$ w prostokącie $(m-1) \times (n-1)$ bez wiersza i kolumny wybranego pola.

Dopełnieniem prostokąta $m \times n$ w prostokącie $m \times (n+p)$ jest prostokąt $m \times p$, więc ze wzoru (22)^[ [[riordan1978|Riordan (1978)]], zadanie 2, s. 184 ]
$$
R_{m,p}(x) = \sum_k (-x)^k {m \choose k} {n \choose k} k! \, R_{m-k,n+p-k}(x).
$$

### Wielomiany trafień dopełnień

Niech $R(x)$ i $Q(x)$ będą wieżomianami szachownic, które dopełniają się w kwadracie o boku $n$, a
$$
N_n(t) = \sum_j N_{n,j} t^j, \qquad M_n(t) = \sum_j M_{n,j} t^j
$$
odpowiadającymi im wielomianami trafień dla $n$ elementów^[ [[riordan1978|Riordan (1978)]], s. 179–180 ].
Wtedy $N_{n,j} = M_{n,n-j}$, bo jeśli $j$ elementów stoi na pozycjach zakazanych przez jedną szachownicę, to pozostałe $n-j$ stoją na pozycjach zakazanych przez drugą.
W języku wielomianów
$$
N_n(t) = t^n M_n(t^{-1}), \qquad M_n(t) = t^n N_n(t^{-1}). \tag{24}
$$
Dla szachownic z poprzedniego przykładu $N_3(t) = D_3(t) = 2 + 3t + t^3$ i $M_3(t) = 1 + 3t^2 + 2t^3$.

Ze wzoru (3) pierwsza z równości (24) przybiera postać
$$
R\big((t-1)E^{-1}\big) \, n! = t^n Q\big((t^{-1} - 1)E^{-1}\big) \, n!,
$$
czyli, po podstawieniu $x = t - 1$,
$$
R(xE^{-1}) \, n! = (1+x)^n \, Q\big({-x}E^{-1}(1+x)^{-1}\big) \, n!. \tag{25}
$$
To **twierdzenie 2** Riordana: jeśli $R(x)$ i $Q(x)$ są wieżomianami szachownic, które dopełniają się w kwadracie o boku $n$, to zachodzi (25), czyli
$$
\sum_k r_k x^k (n-k)! = \sum_k q_k (-x)^k (1+x)^{n-k} (n-k)!.
$$
Dla $x = -1$ po prawej stronie zostaje tylko składnik $k = n$, więc $\sum_k (-1)^k r_k (n-k)! = q_n$: permutacje, które omijają wszystkie pola jednej szachownicy, to rozstawienia $n$ wież na jej dopełnieniu.

### Dopełnienie przekątnej

Przykład 8 uogólnia się na kwadrat o boku $n$^[ [[riordan1978|Riordan (1978)]], zadanie 10, s. 187–188 ].
Wieżomian $Q_n(x)$ dopełnienia przekątnej, czyli szachownicy problemu rencontres, wynosi
$$
Q_n(x) = \sum_{k=0}^n {n \choose k} (-x)^k S_{n-k}(x) = (S - x)^n, \qquad S^k = S_k(x),
$$
na przykład $Q_0 = Q_1 = 1$, $Q_2 = (1+x)^2$ i $Q_3 = 1 + 6x + 9x^2 + 2x^3$.
Spełnia on rekurencje
$$
\begin{aligned}
Q_{n+1}(x) &= (1 + 2nx) Q_n(x) - n(n-2) x^2 Q_{n-1}(x) - n(n-1) x^3 Q_{n-2}(x), \\
Q_n'(x) &= n(n-1) [Q_{n-1}(x) + x Q_{n-2}(x)].
\end{aligned}
$$
Jeśli $Q_n(x) = \sum_k Q_{n,k} x^k$, to
$$
Q_{n,k} = {n \choose k} \frac{\Delta^k (n-k)!}{(n-k)!} = {n \choose k} d_{n,n-k}, \qquad \text{gdzie} \quad d_{n,k} = \frac{\Delta^{n-k} k!}{k!};
$$
na przykład $Q_{n,0} = 1$, $Q_{n,1} = n(n-1)$, $Q_{n,2} = {n \choose 2}(n^2 - 3n + 3)$ i $Q_{n,n} = d_n$, a ponadto $k Q_{n,k} = n(n-1)(Q_{n-1,k-1} + Q_{n-2,k-2})$.
Liczba $k! \, d_{n,k} = \Delta^{n-k} k!$ to liczba permutacji zbioru $n$-elementowego bez punktów stałych wśród ustalonych $n-k$ elementów, czyli $D_n(0, k)$ w oznaczeniach [[#Przykład: niepełne nieporządki|niepełnych nieporządków]].
Liczby $d_{n,k}$ spełniają rekurencje
$$
k d_{n,k} = d_{n,k-1} + d_{n-1,k-1}, \qquad d_{n,k} = (n-k) d_{n-1,k} + d_{n-1,k-1} = (n-1) d_{n-1,k} + (n-k-1) d_{n-2,k},
$$
a ich pierwsze wartości to:

| $n \backslash k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| 0 | 1 | | | | | | | |
| 1 | 0 | 1 | | | | | | |
| 2 | 1 | 1 | 1 | | | | | |
| 3 | 2 | 3 | 2 | 1 | | | | |
| 4 | 9 | 11 | 7 | 3 | 1 | | | |
| 5 | 44 | 53 | 32 | 13 | 4 | 1 | | |
| 6 | 265 | 309 | 181 | 71 | 21 | 5 | 1 | |
| 7 | 1854 | 2119 | 1214 | 465 | 134 | 31 | 6 | 1 |

Odpowiadający $Q_n(x)$ wielomian trafień to^[ [[riordan1978|Riordan (1978)]], zadanie 11, s. 188–189 ]
$$
A_n(t) = \sum_k Q_{n,k} (n-k)! \, (t-1)^k = \sum_k {n \choose k} d_k t^k = (1 + dt)^n = t^n D_n(t^{-1}),
$$
zgodnie z (24): permutacja ma $k$ elementów na polach dopełnienia, gdy ma $n-k$ punktów stałych.
Na przykład $A_2(t) = 1 + t^2$ i $A_3(t) = 1 + 3t^2 + 2t^3$ (to $M_3(t)$ z przykładu 8).
Stąd
$$
\sum_n A_n(t) \frac{u^n}{n!} = \frac{e^{u(1-t)}}{1 - ut}, \qquad A_n(t) = nt A_{n-1}(t) + (1-t)^n,
$$
a [[#Wielomian trafień prostokąta|wzór (13)]] daje $n! \, Q_n(x) = \sum_k {n \choose k} d_k R_{n,k}(x)$.

W prostokącie o $n$ wierszach i $m \le n$ kolumnach dopełnienie $m$ pól $(i, i)$ ma wieżomian^[ [[riordan1978|Riordan (1978)]], zadanie 12, s. 189–190 ]
$$
Q_{n,m}(x) = \sum_k {m \choose k} (-x)^k R_{n-k,m-k}(x) = \sum_k {m \choose k} d_{n,n-k} \, x^k,
$$
spełniający dla $m < n$ rekurencję $Q_{n,m}(x) = Q_{n-1,m}(x) + mx \, Q_{n-1,m-1}(x)$.
Odpowiadający mu wielomian trafień dla $n$ elementów to $A_{n,m}(t) = (d+1)^{n-m} (1 + td)^m = t^m D_n(t^{-1}, n-m)$.

%% Sprawdzone numerycznie: (22) na 60 losowych szachownicach w prostokątach do 4 × 5; przykład 8 (oba rachunki, N_3 i M_3); (23) na 60 losowych szachownicach, zarówno dla rozkładu względem pola, jak i dla dowolnego formalnego podziału R(x) na składniki x^j R_j(x); (24), (25) i wniosek dla x = −1 na 40 losowych szachownicach w kwadratach do 5 × 5. Błędów nie znaleziono. %%
%% Dopisane (nie ma ich u Riordana): opis dowodu (22) w terminach rozstawień wież (Riordan opisuje go w języku N(a'b'c'…) z twierdzenia 3.1), uwaga „z dokładnością do przestawienia kolumn” (dopełnienie przekątnej nie jest dosłownie planszą ménage z permutacje-z-ograniczeniami.md, tylko staje się nią po przestawieniu kolumn; wieżomiany są równe), przykład (23) dla rozkładu względem pola i wniosek z twierdzenia 2 dla x = −1. Terminologia: complement – dopełnienie. %%

## Równoważność

Szachownice, które można upodobnić do siebie, przestawiając wiersze lub kolumny albo zamieniając wiersze z kolumnami, mają te same wieżomiany^[ [[riordan1978|Riordan (1978)]], s. 180 ].
Takie szachownice nazywa się **równoważnymi** i oznacza symbolem $\sim$; na przykład

```
× ×   ∼   ×
          ×

× × ×   ∼   × ×     ∼     × ×
× ×         × × ×       × × ×
×           ×             ×
```

Są też mniej oczywiste przypadki równoważności^[ [[riordan1978|Riordan (1978)]], s. 180–181 ]:

```
(a)   × ×   ∼   × × ×
      × ×           ×

(b)   × × ×   ∼   × × ×   ∼   × × × ×
      × ×           ×                 ×
                    ×

(c)   × × ×   ∼   × ×
      ×           × ×
        ×           ×
          ×           ×

(d)     × ×   ∼   ×
      ×   ×       ×
      × ×         × ×
                    × ×
```

Te szachownice nie są przystające, a mimo to mają te same wieżomiany: (a) $1 + 4x + 2x^2$, (b) $1 + 5x + 4x^2$, (c) $1 + 6x + 9x^2 + 4x^3$, (d) $1 + 6x + 9x^2 + 2x^3$.
Wieżomiany (b) i (c) rozkładają się na czynniki, które same są wieżomianami: $1 + 5x + 4x^2 = (1+x)(1+4x)$ i $1 + 6x + 9x^2 + 4x^3 = (1+x)^2(1+4x)$.
Natomiast $1 + 6x + 9x^2 + 2x^3 = (1 + 4x + x^2)(1 + 2x)$, ale $1 + 4x + x^2$ wieżomianem nie jest.
Szachownica o takim wieżomianie miałaby cztery pola, z których tylko jedna para, powiedzmy $a$ i $b$, się nie atakuje.
Każde z dwóch pozostałych pól atakowałoby wtedy i $a$, i $b$, czyli leżałoby w wierszu jednego z nich i kolumnie drugiego.
Te dwa pola są różne, więc jedno leżałoby w wierszu $a$ i kolumnie $b$, a drugie w wierszu $b$ i kolumnie $a$; ale takie dwa pola się nie atakują.

Kiedy dwie szachownice są równoważne?
Riordan pisze, że pełnej odpowiedzi nie znaleziono, ale coś mówią o tym następujące twierdzenia.

### Twierdzenia o równoważności

Pierwsze pochodzi od Irvinga Kaplansky'ego (z prywatnej korespondencji)^[ [[riordan1978|Riordan (1978)]], s. 181 ].
Weźmy prostokąt o $m$ wierszach i $n + p$ kolumnach.
Niech jego część $m \times n$ będzie w całości wypełniona i tworzy szachownicę $C$ o wieżomianie $R_{m,n}(x)$, a dwie równoważne szachownice $A$ i $B$ mieszczą się w pozostałej części $m \times p$.
Przez $A + C$ oznacza się szachownicę złożoną z pól $A$ i $mn$ pól $C$.

**Twierdzenie 3.** Jeśli szachownice $A$ i $B$ są równoważne, czyli mają ten sam wieżomian, to $A + C$ i $B + C$ też są równoważne.

Dowód.
Niech $R(x, A) = R(x, B) = \sum r_k x^k$ i $R(x, A + C) = \sum R_k x^k$.
Wtedy
$$
R_k = \sum_{j=0}^k r_j {m-j \choose k-j} {n \choose k-j} (k-j)!,
$$
bo gdy na $A$ stoi $j$ wież, to na $C$ żadna wieża nie może stać w tych samych wierszach, a ${m-j \choose k-j}{n \choose k-j}(k-j)!$ to liczba rozstawień $k - j$ wież na prostokącie $(m-j) \times n$.
Ten sam wzór daje współczynniki wieżomianu $B + C$, więc $R(x, B + C) = R(x, A + C)$.

Przykładami tego twierdzenia są równoważność (a) i pierwsza z równoważności (b).
W (a) wystarczy wziąć $m = 2$, $n = 1$ i $p = 2$: szachownica $A$ złożona z dwóch pól jednego wiersza i szachownica $B$ złożona z dwóch pól jednej kolumny mają ten sam wieżomian $1 + 2x$, a $A + C$ i $B + C$ to, z dokładnością do przestawienia kolumn, prawa i lewa szachownica z (a).

Drugie twierdzenie obejmuje pierwsze^[ [[riordan1978|Riordan (1978)]], s. 181–182 ].

**Twierdzenie 4.** Jeśli dwie szachownice są równoważne, to ich dopełnienia w dowolnym prostokącie też są równoważne.

Wynika to od razu ze [[#Dopełnienia|wzoru (22)]].
Twierdzenie 3 jest jego szczególnym przypadkiem.
Niech $D$ oznacza całkowicie wypełniony prostokąt $m \times p$, a $D - A$ i $D - B$ dopełnienia $A$ i $B$ w $D$.
Z twierdzenia 4 $D - A \sim D - B$.
Dopełnieniem $D - A$ w prostokącie $C + D$ o wymiarach $m \times (n+p)$ jest $A + C$, a dopełnieniem $D - B$ jest $B + C$, więc z twierdzenia 4 $A + C \sim B + C$.

Trzecie twierdzenie jest nieco inne i niemal oczywiste (wynika ze [[#Rozkład względem pola|wzoru (7)]])^[ [[riordan1978|Riordan (1978)]], s. 182 ].

**Twierdzenie 5.** Dwie szachownice są równoważne, jeśli przy rozkładzie względem pojedynczego pola mają równoważne szachownice włączenia i równoważne szachownice wyłączenia.

Równoważność (d) da się udowodnić twierdzeniem 5, ale nie twierdzeniem 4.
Rozkłady względem pojedynczego pola to
$$
\begin{bmatrix} & \times & \times \\ \times & & \times \\ \times & \times & \end{bmatrix} = \begin{bmatrix} & & \times \\ \times & & \times \\ \times & \times & \end{bmatrix} + x \begin{bmatrix} \times & \times \\ \times & \end{bmatrix},
\qquad
\begin{bmatrix} \times & & \\ \times & & \\ \times & \times & \\ & \times & \times \end{bmatrix} = \begin{bmatrix} \times & & \\ \times & \times & \\ & \times & \times \end{bmatrix} + x \begin{bmatrix} \times & \\ \times & \times \end{bmatrix};
$$
w obu szachownice wyłączenia mają wieżomian $1 + 5x + 6x^2 + x^3$, a szachownice włączenia $1 + 3x + x^2$.

Kłopot z twierdzeniem 5 polega na znalezieniu odpowiednich pól.
Pomaga w tym następująca definicja: dwa pola danej szachownicy są **równoważne ze względu na rozkład**, jeśli równoważne są ich szachownice włączenia albo ich szachownice wyłączenia.
Ze wzoru (7), w którym rozkłada się wieżomian jednej i tej samej szachownicy, równoważność szachownic włączenia pociąga równoważność szachownic wyłączenia i na odwrót.

### Więcej przykładów

Z twierdzenia 3 wynikają równoważności^[ [[riordan1978|Riordan (1978)]], zadanie 13, s. 190 ]

```
× × ×   ∼   × ×
  ×         × ×

× × × × ×   ∼   × × ×
  × × ×         × × ×
    ×           × × ×
```

i ogólnie „piramida” o wierszach długości $2n-1, 2n-3, \ldots, 3, 1$ jest równoważna kwadratowi o boku $n$.
Porównanie liczb pól daje stąd tożsamość $1 + 3 + \ldots + (2n-1) = n^2$.
Dowód idzie przez indukcję.
Środkowa kolumna piramidy jest pełna, więc z twierdzenia 3 wystarczy pokazać, że piramida bez środkowej kolumny jest równoważna prostokątowi $n \times (n-1)$.
Górny wiersz tej szachownicy jest pełny, a pod nim leży mniejsza piramida bez środkowej kolumny, z założenia indukcyjnego równoważna prostokątowi $(n-1) \times (n-2)$.
Twierdzenie 3 (dla wierszy zamiast kolumn) pozwala ją nim zastąpić.
Powstaje pełny prostokąt $n \times (n-2)$ i $n$ pozostałych pól górnego wiersza, a te pola (wieżomian $1 + nx$) można z kolei zastąpić pełną kolumną.

W szachownicy trójkątnej o wierszach długości $1, 2, \ldots, n$ pola na przeciwprostokątnej są równoważne ze względu na rozkład, i tak samo pola na każdej prostej do niej równoległej^[ [[riordan1978|Riordan (1978)]], zadanie 4, s. 185 ].

Szachownica jest **samodopełniająca się** w prostokącie $m \times n$, jeśli jest równoważna swojemu dopełnieniu w tym prostokącie^[ [[riordan1978|Riordan (1978)]], zadanie 5, s. 185 ].
Współczynniki o nieparzystych wskaźnikach jej wieżomianu muszą wtedy spełniać zależności takie jak
$$
2 r_1 = mn, \qquad 24 r_3 = 12(m-2)(n-2) r_2 - m^{\underline{3}} n^{\underline{3}},
$$
natomiast współczynniki o parzystych wskaźnikach nie są wyznaczone.
W prostokącie $2 \times 2$ obie szachownice

```
× ×       ×
            ×
```

są samodopełniające się, ale mają różne wieżomiany, $1 + 2x$ i $1 + 2x + x^2$.
W prostokącie $2 \times 4$ szachownice

```
× ×       × × ×
× ×       ×
```

mają ten sam wieżomian $1 + 4x + 2x^2$, a również samodopełniająca się szachownica

```
× ×
    × ×
```

ma wieżomian $1 + 4x + 4x^2$.

### Szachownice spójne o niewielu polach

Tablica 1 u Riordana zawiera wszystkie różne wieżomiany spójnych szachownic o co najwyżej sześciu polach, wraz z szachownicami^[ [[riordan1978|Riordan (1978)]], tablica 1, s. 193–194 ]:

| Liczba pól | Wieżomiany |
|---|---|
| 1 | $1 + x$ |
| 2 | $1 + 2x$ |
| 3 | $1 + 3x$, $1 + 3x + x^2$ |
| 4 | $1 + 4x$, $1 + 4x + 2x^2$, $1 + 4x + 3x^2$ |
| 5 | $1 + 5x$, $1 + 5x + 3x^2$, $1 + 5x + 4x^2$, $1 + 5x + 5x^2$, $1 + 5x + 5x^2 + x^3$, $1 + 5x + 6x^2 + x^3$ |
| 6 | $1 + 6x$, $1 + 6x + 4x^2$, $1 + 6x + 6x^2$, $1 + 6x + 7x^2$, $1 + 6x + 8x^2$, $1 + 6x + 7x^2 + x^3$, $1 + 6x + 7x^2 + 2x^3$, $1 + 6x + 8x^2 + 2x^3$, $1 + 6x + 9x^2 + 2x^3$, $1 + 6x + 9x^2 + 3x^3$, $1 + 6x + 9x^2 + 4x^3$, $1 + 6x + 10x^2 + 4x^3$ |

Dla siedmiu pól różnych wieżomianów jest już $24$.

Dla każdego $n$ jedynym dwumianem jest $1 + nx$^[ [[riordan1978|Riordan (1978)]], s. 182–183 ].
„Największy” wieżomian $L_n(x)$, czyli ten o największej sumie współczynników, wyznaczają warunki $L_0(x) = 1$, $L_1(x) = 1 + x$ i rekurencja
$$
L_n(x) = L_{n-1}(x) + x L_{n-2}(x). \tag{26}
$$
Szachownicą o wieżomianie $L_n(x)$ są schodki
```
× ×
  × ×
    × ×
      ⋱
```
(z $n$ polami), czyli, jak się okaże, szachownica zredukowanego [[permutacje-z-ograniczeniami#Problem ménage|problemu ménage]] przy prostym, a nie okrągłym stole.

Riordan uzasadnia to indukcją z rozkładu względem pola.
$L_1(x) = 1 + x$ jest największym (i jedynym) wieżomianem jednego pola.
Rozkład względem pola daje dla dowolnej spójnej szachownicy o $n$ polach wieżomian postaci
$$
R_n(x) = P_{n-1}(x) + x Q_{n-k}(x), \qquad k > 1,
$$
gdzie wskaźnik oznacza liczbę pól: w szachownicy spójnej włączenie pola wyklucza co najmniej jedno inne pole.
Jeśli więc $L_j(x)$ jest największy dla każdego $j < n$, to największy dla $n$ jest $L_n(x)$ (gdy $P_{n-1} = L_{n-1}$ i $Q_{n-k} = L_{n-2}$).
To jednak tylko szkic, bo szachownice $P$ i $Q$ nie muszą być spójne, a wśród niespójnych $L_j$ nie jest największy: dwa pola w różnych wierszach i kolumnach mają wieżomian $(1+x)^2 = 1 + 2x + x^2$, a $L_2(x) = 1 + 2x$.

Z (26) i warunków początkowych wynika
$$
L_n(x) = 1 + nx + {n-1 \choose 2} x^2 + \ldots + {n-k+1 \choose k} x^k + \ldots + {n-m+1 \choose m} x^m, \tag{27}
$$
gdzie $m = \lfloor (n+1)/2 \rfloor$.
Suma współczynników $L_n(1)$ spełnia rekurencję Fibonacciego z $L_0(1) = 1$ i $L_1(1) = 2$, więc jest [[liczby-fibonacciego|liczbą Fibonacciego]] $F_{n+2}$.

%% Sprawdzone numerycznie: wieżomiany wszystkich narysowanych szachownic (także oczywistych równoważności) i rozkłady na czynniki; to, że żadna szachownica o 4 polach nie ma wieżomianu 1 + 4x + x² (przegląd wszystkich 4-elementowych podzbiorów kwadratu 4 × 4); wzór na R_k z dowodu twierdzenia 3 na 60 losowych szachownicach; (a) jako A + C; twierdzenie 4 dla par (a)–(d) w kilku prostokątach i dla wszystkich szachownic 3 × 3 w prostokącie 3 × 4; rozkłady z przykładu do twierdzenia 5; tablica 1: przegląd wszystkich spójnych szachownic o n ≤ 7 polach daje dla n = 1, …, 6 dokładnie wieżomiany z tablicy (1, 1, 2, 3, 6, 12 wieżomianów), a dla n = 7 wieżomianów jest 24; dla n ≤ 7 jedynym dwumianem jest 1 + nx, jedynym wieżomianem o największej sumie współczynników jest L_n(x), schodki z n polami mają wieżomian L_n(x), a L_n(x) spełnia (27). %%
%% Błąd w książce: na s. 182, w dowodzie, że twierdzenie 4 obejmuje twierdzenie 3, stoi „the complement of D − B on the same rectangle is A + B and, by Theorem 4 again, A + B ∼ A + C”; powinno być B + C w obu miejscach. Do sprawdzenia w egzemplarzu, bo odczytane ze skanu. Szkic dowodu, że L_n(x) jest największy, ma lukę opisaną w tekście; samo twierdzenie zgadza się dla n ≤ 7 (w języku grafów: liczba wszystkich skojarzeń, czyli indeks Hosoyi, spójnego grafu dwudzielnego o n krawędziach). %%
%% Dopisane (nie ma ich u Riordana): rozkłady (b) i (c) na czynniki, uzasadnienie, że 1 + 4x + x² nie jest wieżomianem, rozkład (a) jako A + C, wieżomiany szachownic włączenia i wyłączenia w przykładzie do twierdzenia 5, liczba 24 wieżomianów dla siedmiu pól, uwaga o luce w dowodzie dla L_n(x) i związek L_n(1) = F_(n+2) z liczbami Fibonacciego. Plansze w (a)–(d) przerysowane ze skanu; dokładne położenie niektórych pól (np. dolnych pól w środkowej szachownicy z (b)) może się różnić od oryginału, ale wieżomiany się zgadzają. Twierdzenie 3 Riordan zawdzięcza Irvingowi Kaplansky'emu (prywatna korespondencja), nie żadnej z jego prac z bibliografii rozdziału. Terminologia: equivalent – równoważne; equivalent for expansion – równoważne ze względu na rozkład; inclusion/exclusion board – szachownica włączenia/wyłączenia. %%
%% Zadania do rozdziału 7 (s. 184–193), sprawdzone numerycznie: 1 (wartości S_1–S_4, obie rekurencje, funkcja tworząca i równania dla niej z części (b)); 2 dla m ≤ 5, n, p ≤ 4; 3 (permanent dla n ≤ 6 i obie rekurencje; f_k = D_k(t, 1) to dopowiedzenie); 4 dla n ≤ 7, wszystkie proste równoległe do przeciwprostokątnej, zarówno szachownice włączenia, jak i wyłączenia; 5 dla wszystkich szachownic w prostokątach do 3 × 4 i 2 × 5 (w 3 × 3 samodopełniających się nie ma, bo mn jest nieparzyste) i przykłady; 10, 11, 12 w całości (tabela d_(n,k) się zgadza; w skanie „30)” to 309); 13 dla n ≤ 5 (dowód indukcyjny dopisany; to szczególny przypadek kryterium Goldmana–Joichiego–White'a dla szachownic Ferrersa); 14 w całości, także po przepisaniu na oznaczenia przykładu 2. Uwaga: w zadaniu 14 Riordan pisze D_n(t, m) dla m ograniczonych elementów, a w przykładzie 2 drugi argument to liczba elementów dowolnych, n − m; w notatce wszystko zapisano w oznaczeniach przykładu 2. Zadania 6–9 i 15–20 trafiły do permutacje-z-ograniczeniami.md i dopasowywanie-kart.md. %%
