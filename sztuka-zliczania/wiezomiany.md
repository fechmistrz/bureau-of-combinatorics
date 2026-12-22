# Wieżomiany

**Problem wież** (ang. *problem of the rooks*) polega na zliczeniu sposobów rozstawienia $k$ nieatakujących się wież na danej szachownicy, czyli takich, w których żadne dwie wieże nie stoją w tym samym wierszu ani w tej samej kolumnie^[ [[riordan1978|Riordan (1978)]], s. 164–165 ].
Szachownicą jest tu dowolny układ pól ułożonych w wiersze i kolumny, jak plansze w notatce o [[permutacje-z-ograniczeniami|permutacjach z ograniczeniami pozycji]].
Każdy problem permutacji z ograniczeniami pozycji sprowadza się do problemu wież na szachownicy złożonej z pól zakazanych, czyli tych z krzyżykami.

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
Zależności tego rodzaju dla liczb $N_{n-k}(0)$ podaje Yamamoto.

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

%% Sprawdzone numerycznie: wzory (1), (2a), (3a), r_k = C(n, k)·(m)_k oraz (4) i (5) dla wszystkich k na 60 losowych szachownicach z n ≤ 6; Δ^k 0! = d_k dla k ≤ 8; D_n(t) = Σ C(n, k) d_(n−k) t^k i rekurencja D_n(t) = n D_(n−1)(t) + (t − 1)^n dla n ≤ 7; w przykładzie 2 wszystkie postacie D_n(t, n − m), obie rekurencje i tabela dla n ≤ 6; stały czynnik dla elementów jednakowych na przykładzie z krotnościami 2, 3, 1 (czynnik 2!·3!·1! = 12). Błędów nie znaleziono. %%
%% Dopisane (nie ma ich u Riordana): rachunek S_k = Σ C(j, k) N_j (Riordan powołuje się na wzór (3.5a) z rozdziału 3), uwaga o N_n(0), wyjaśnienie (3a) przez x^j ↦ j!(1 − t)^(n−j), średnia liczba trafień r_1/n z odwołaniem do nieporzadki.md, postać stałego czynnika dla elementów jednakowych, wniosek o permutacjach z k punktami stałymi i rekurencja Eulera dla t = 0. Riordan pisze D_k = Δ^k 0! („displacement numbers” z rozdziału 3); tu d_k, jak w nieporzadki.md, a D_n(t) zostaje dla wielomianu trafień. Odwołania Riordana do rozdziału 3: wzór (3.5) przy momentach silniowych, (3.15) jako sprawdzenie NS_k = C(n, k)(n − k)!, (3.18) dla D_n(t) = (D + t)^n i (3.20) dla rekurencji. %%
%% Yamamoto to u Riordana pozycja 15 bibliografii rozdziału 7; do uzupełnienia razem z bibliografią rozdziału. %%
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
