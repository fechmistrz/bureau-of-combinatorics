# Kombinacje

**Kombinacja** to po prostu podzbiór. Dokładniej, jeśli $A$ jest zbiorem $n$-elementowym, to dowolny podzbiór $X \subseteq A$ liczący $r$ elementów (taki, że $|X| = r$) nazywa się **$r$-kombinacją bez powtórzeń**.

Na przykład są cztery 3-kombinacje zbioru $A = \{a, b, c, d\}$: $\{a, b, c\}$, $\{a, b, d\}$, $\{a, c, d\}$, $\{b, c, d\}$.
Wszystkich $r$-kombinacji zbioru $n$-elementowego jest
$$
{n \choose r} := \frac{n!}{r! \cdot (n-r)!},
$$
patrz [[wspolczynniki-dwumianowe|współczynniki dwumianowe]].

Są jeszcze **kombinacje z powtórzeniami**, które wbrew nazwie mogą, ale nie muszą zawierać powtórzeń: dowolny wielozbiór $X$ złożony z elementów zbioru $A$ i liczący $r$ elementów nazywa się **$r$-kombinacją z powtórzeniami**.
Jest dziesięć 2-kombinacji z powtórzeniami zbioru $A = \{a, b, c, d\}$: $\{a,b\}$, $\{a,c\}$, $\{a,d\}$, $\{b,c\}$, $\{b,d\}$, $\{c,d\}$, $\{a,a\}$, $\{b,b\}$, $\{c,c\}$, $\{d,d\}$.
Ogólnie takich kombinacji jest ${n+r-1 \choose r}$ (patrz zadanie o nierozróżnialnych kulach w notatce o [[zliczanie-funkcji|zliczaniu funkcji]]).

%% Wzór C(n+r-1, r) dopisany (w LaTeXu był tylko przykład z dziesięcioma kombinacjami; wzór zgodny ze zliczaniem, patrz zliczanie-funkcji.md). Dziesięć 2-kombinacji z powtórzeniami sprawdzone zliczaniem. %%

## Kombinacje bez kolejnych liczb

Ile jest $r$-kombinacji zbioru $\{1, 2, \ldots, n\}$, które nie zawierają dwóch kolejnych liczb całkowitych?
Na przykład dla $n = 7$ i $r = 3$ jest dziesięć takich kombinacji: $\{1,3,5\}$, $\{1,3,6\}$, $\{1,3,7\}$, $\{1,4,6\}$, $\{1,4,7\}$, $\{1,5,7\}$, $\{2,4,6\}$, $\{2,4,7\}$, $\{2,5,7\}$, $\{3,5,7\}$.

Rozwiązanie (od Chena i Koha^[ [[chenkoh1992|Chen, Koh, Principles and techniques in combinatorics]], s. 28, 29, 44, 45 ]).
Funkcja
$$
f(\{s_1, s_2, \ldots, s_r\}) = \{s_1, s_2 - 1, \ldots, s_r - (r-1)\},
$$
gdzie $s_1 < s_2 < \ldots < s_r$, zadaje bijekcję szukanych $r$-kombinacji na wszystkie $r$-kombinacje zbioru $\{1, 2, \ldots, n - r + 1\}$ bez dodatkowych ograniczeń (patrz [[regula-bijekcji|reguła bijekcji]]).
Zatem szukanych $r$-kombinacji jest ${n - r + 1 \choose r}$.

Ten sam problem pojawia się w notatce o [[wspolczynniki-dwumianowe|współczynnikach dwumianowych]].

%% Etykieta w LaTeXu: fgdfgbkdfvbdfokvmdfv. W rozwiązaniu w LaTeXu było niewykorzystane zdanie „oznaczmy zbiór szukanych r-kombinacji przez A”; pominięte. Wzór i lista dziesięciu kombinacji dla n = 7, r = 3 sprawdzone zliczaniem (wzór dla n ≤ 12). %%

## Punkty równoodległe od danego punktu

Niech $S$ będzie zbiorem $n$ punktów na płaszczyźnie takim, że:

- żadne trzy punkty z $S$ nie są współliniowe oraz
- dla każdego punktu $P \in S$ istnieje co najmniej $k$ punktów $S$, które są równoodległe od $P$.

Pokazać, że $\sqrt{2n} + 1/2 \ge k$.

Zadanie pochodzi z Międzynarodowej Olimpiady Matematycznej (IMO, 1989, zadanie 3); występuje u Chena i Koha^[ [[chenkoh1992|Chen, Koh, Principles and techniques in combinatorics]], s. 23 (numer strony do sprawdzenia) ].

Rozwiązanie. Każdą prostą, która łączy pewne dwa punkty $S$, nazywa się krawędzią.
Ponieważ żadne trzy punkty nie leżą na jednej prostej, liczba krawędzi wynosi
$$
l = {n \choose 2}.
$$
Dla każdego punktu $P \in S$ można narysować okrąg $C(P)$ o środku w $P$, na którym leży co najmniej $k$ punktów $S$; tworzą one co najmniej ${k \choose 2}$ krawędzi (cięciw tego okręgu).
Wszystkich krawędzi, razem z krotnościami, jest więc co najmniej $n {k \choose 2}$.
Niektóre krawędzie liczy się więcej niż raz: krawędź jest liczona więcej niż raz dokładnie wtedy, gdy jest wspólną cięciwą kilku okręgów.
Środki takich okręgów leżą na symetralnej tej cięciwy, więc żadne trzy okręgi nie mogą mieć wspólnej cięciwy (środki byłyby współliniowe), a każda krawędź jest liczona co najwyżej dwa razy.
Dwa okręgi mają co najwyżej jedną wspólną cięciwę, a par okręgów jest ${n \choose 2}$, więc
$$
l \ge n {k \choose 2} - {n \choose 2}.
$$
Uwzględniając $l = {n \choose 2}$ dostaje się
$$
\begin{aligned}
n {k \choose 2} - {n \choose 2} & \le {n \choose 2}, \\
k^2 - k - 2(n-1) & \le 0, \\
\frac 12 \left(1 + \sqrt{1 + 8(n-1)}\right) & \ge k, \\
\sqrt{2n} + \frac 12 & \ge k,
\end{aligned}
$$
a to było do udowodnienia.

%% Etykiety w LaTeXu: imo_1989_3, l_n_choose_2. W LaTeXu numer strony u Chena i Koha był zapisany jako „s. 23?”. W rozwiązaniu w LaTeXu było „Dwa okręgi mogą mieć co najwyżej jedną wspólną cięciwę, a jest ich n”, poprawione na „par okręgów jest C(n,2)”; dopisane też uzasadnienie, że żadna krawędź nie jest liczona więcej niż dwa razy (w treści zadania brak trzech współliniowych punktów gwarantuje, że środki trzech okręgów nie leżą na jednej symetralnej). Ciąg nierówności sprawdzony numerycznie: z k(k-1) ≤ 2(n-1) wynika k ≤ sqrt(2n) + 1/2 dla n < 400. Dopisane też „co najmniej” przy liczbie krawędzi n·C(k,2) (w LaTeXu: „co najmniej k punktów”, a potem dokładnie C(k,2) krawędzi). %%

## Rycerze króla Artura

Dwudziestu pięciu rycerzy króla Artura zasiada przy swoim zwyczajowym okrągłym stole.
Spośród nich wybrano trzech (każdy wybór trzech rycerzy jest jednakowo prawdopodobny) i wysłano ich, żeby zabili groźnego smoka.
Niech $P$ będzie prawdopodobieństwem, że co najmniej dwóch z tych trzech rycerzy siedziało obok siebie.
Jeśli $P$ zapisze się w postaci ułamka nieskracalnego, to ile wynosi suma licznika i mianownika?

Zadanie pochodzi z amerykańskiego konkursu AIME (1983, zadanie 7); występuje u Chena i Koha^[ [[chenkoh1992|Chen, Koh, Principles and techniques in combinatorics]], s. 56 ].

%% W LaTeXu zadanie stało po angielsku w luźnych notatkach w sekcji o zliczaniu funkcji; jako zadanie o wyborze nieprzylegających miejsc przy okrągłym stole przeniesione tutaj, do kombinacji. Przetłumaczone; pominięta adnotacja o adresie AMC (Walter E. Mientka) do pytań o AIME. Rozwiązania w LaTeXu nie było. Odpowiedź (sprawdzona zliczaniem): trójek rycerzy bez sąsiadów jest 1750 (= 25/22 · C(22,3)), więc P = 1 - 1750/2300 = 11/46 i szukana suma wynosi 57. %%
