# Dopasowywanie kart

**Dopasowywanie kart** (ang. *card matching*) to zliczanie dopasowań w losowo ułożonych taliach kart^[ [[riordan1978|Riordan (1978)]], s. 174 ].
Dla dwóch talii dopasowanie to para jednakowych kart na tej samej pozycji w obu taliach.
Dla większej liczby talii możliwości jest więcej: dopasowaniem mogą być jednakowe karty na tej samej pozycji we wszystkich taliach albo na przykład w co najmniej $k$ spośród $n$ talii.
W ogólnym przypadku skład talii, czyli liczba kart każdego rodzaju, jest dowolny.

## Dwie talie

Gdy talie są dwie, można bez straty ogólności przyjąć, że mają tyle samo kart: krótszą uzupełnia się nowymi kartami, różnymi od dotychczasowych, co nie dodaje żadnych dopasowań^[ [[riordan1978|Riordan (1978)]], s. 174–175 ].
Liczy się względne, a nie bezwzględne położenie kart, więc jedną talię można ułożyć w ustalonym porządku i porównywać ze wszystkimi ułożeniami drugiej.
Ten porządek wyznacza pozycje, na których mogą wystąpić dopasowania, a skład drugiej talii wyznacza karty, które mogą się na nich dopasować.
Jeśli jest $s$ rodzajów kart, a rodzaju $i$ jest $n_i$ kart w pierwszej talii i $m_i$ w drugiej, to pola dopasowań tworzą $s$ rozłącznych [[wiezomiany#Szachownice prostokątne|prostokątów]], z których $i$-ty ma wymiary $n_i \times m_i$.
Ze [[wiezomiany#Szachownice rozłączne|wzoru (6)]] wieżomian jest więc równy
$$
R(x) = R_{n_1,m_1}(x) \, R_{n_2,m_2}(x) \cdots R_{n_s,m_s}(x), \tag{20}
$$
a [[wiezomiany#Wieżomian i wielomian trafień|twierdzenie 1]] daje z niego wielomian trafień, w którym trafieniami są dopasowania.
Karty drugiej talii liczy się przy tym jak rozróżnialne, więc wszystkich ułożeń jest $n!$; dla kart nierozróżnialnych wielomian zmienia się tylko o [[wiezomiany#Elementy jednakowe|stały czynnik]].

Najprostszy przypadek to dwie talie kart ponumerowanych od $1$ do $n$.
Wieżomianem jest wtedy $(R_{1,1})^n = (1+x)^n$, a wielomianem trafień $D_n(t)$ z [[wiezomiany#Przykład: nieporządki|przykładu o nieporządkach]].

Zwykła talia ma cztery kolory po 13 kart (figurom można nadać numery 11, 12, 13), więc karty można dopasowywać według wartości albo według koloru.
Dopasowywaniu według wartości odpowiada wieżomian $[R_{4,4}(x)]^{13}$, a według koloru $[R_{13,13}(x)]^4$.
Riordan pisze, że bezpośredni rachunek jest w obu przypadkach prosty, ale żmudny, i zwykle zastępuje się go [[#Przybliżenia|przybliżeniami]].
Komputer liczy to jednak bez trudu: prawdopodobieństwo, że żadna para kart nie będzie dopasowana, wynosi około $0{,}016233$ przy dopasowywaniu według wartości i około $3{,}79 \cdot 10^{-7}$ według koloru.
Średnia liczba dopasowań to w obu przypadkach liczba pól szachownicy podzielona przez $52$ (patrz [[wiezomiany#Momenty silniowe|momenty silniowe]]), czyli odpowiednio $4$ i $13$.

## Dwa rodzaje kart

Niech każda z dwóch talii ma $p$ kart oznaczonych $a$ i $q$ kart oznaczonych $b$^[ [[riordan1978|Riordan (1978)]], przykład 6, s. 175–176 ].
Wieżomianem jest wtedy $R_{p,p} R_{q,q} = S_p S_q$, gdzie $S_p = R_{p,p}$ oznacza wieżomian kwadratu.
Dla $p = q = 2$
$$
S_2(x) = 1 + 4x + 2x^2, \qquad S_2^2(x) = 1 + 8x + 20x^2 + 16x^3 + 4x^4,
$$
a wielomian trafień to
$$
N_{22}(t) = 4! + 8 \cdot 3! \, (t-1) + 20 \cdot 2 \, (t-1)^2 + 16 (t-1)^3 + 4 (t-1)^4 = 4(1 + 4t^2 + t^4).
$$
Riordan zauważa, że duża część tego rachunku idzie „na marne”, na otrzymanie zerowych współczynników, więc w ogólnym przypadku taki sposób się nie opłaca.

Prościej jest tak.
Niech pierwsza talia leży w ustalonym porządku, a w drugiej będzie $k$ dopasowań kart $a$.
Wtedy na pozycjach kart $a$ leży $p-k$ kart $b$, na pozycjach kart $b$ leży $p-k$ kart $a$, a kart $b$ dopasowanych jest $q-p+k$:

| karty \ pozycje | $a$ | $b$ |
|---|---|---|
| $a$ | $k$ | $p-k$ |
| $b$ | $p-k$ | $q-p+k$ |

Liczba dopasowań to suma liczb na przekątnej, $q-p+2k$.
Osiąga się ją na
$$
p! \, q! {p \choose k} {q \choose p-k}
$$
sposobów: wybiera się pozycje $a$ i pozycje $b$, na których mają leżeć karty $a$, a potem kolejność kart $a$ i kart $b$.
Stąd
$$
N_{pq}(t) = p! \, q! \sum_k {p \choose k} {q \choose p-k} t^{q-p+2k} = p! \, q! \sum_k {p \choose k} {q \choose k} t^{p+q-2k}.
$$
Oto kilka wielomianów $A_{pq}(t) = N_{pq}(t) / (p! \, q!)$ dla $p \le q$:

| $p + q$ | $p = 0$ | $p = 1$ | $p = 2$ |
|---|---|---|---|
| 1 | $t$ | | |
| 2 | $t^2$ | $1 + t^2$ | |
| 3 | $t^3$ | $2t + t^3$ | |
| 4 | $t^4$ | $3t^2 + t^4$ | $1 + 4t^2 + t^4$ |

Z symetrii $A_{pq}(t) = A_{qp}(t)$, a z rekurencji dla współczynników dwumianowych
$$
A_{pq}(t) = t A_{p,q-1}(t) + t A_{p-1,q}(t) + (1 - t^2) A_{p-1,q-1}(t).
$$

Ze [[wiezomiany#Wielomian trafień prostokąta|wzoru (13)]] i powyższego wyniku dostaje się tożsamość
$$
{p+q \choose p} S_p(x) S_q(x) = \sum_k {p \choose k} {q \choose k} R_{p+q,p+q-2k}(x),
$$
a z [[wiezomiany#Wielomiany Laguerre'a|wzorem (11)]], $R_{n,n+\alpha}(x) = n! \, x^n L_n^{(\alpha)}(-x^{-1})$, przybiera ona postać
$$
(p+q)! \, L_p(x) L_q(x) = \sum_k {p \choose k} {q \choose k} (p+q-2k)! \, x^{2k} L_{p+q-2k}^{(2k)}(x),
$$
gdzie, jak zwykle, $L_p(x) = L_p^{(0)}(x)$.

Dla $p = q$ jest $A_{pp}(t) = \sum_k {p \choose k}^2 t^{2k} = a_p(t^2)$, gdzie^[ [[riordan1978|Riordan (1978)]], zadanie 15, s. 191 ]
$$
a_p(u) = \sum_k {p \choose k}^2 u^k, \qquad a_0(u) = 1, \quad a_1(u) = 1 + u, \quad a_2(u) = 1 + 4u + u^2.
$$
Wielomiany te spełniają rekurencję
$$
p \, a_p(u) = (2p-1)(1+u) \, a_{p-1}(u) - (p-1)(1-u)^2 a_{p-2}(u),
$$
a porównanie jej z rekurencją $n P_n(u) = (2n-1) u P_{n-1}(u) - (n-1) P_{n-2}(u)$ dla wielomianów Legendre'a daje
$$
a_n(u) = (1-u)^n P_n\left(\frac{1+u}{1-u}\right).
$$

Talie mogą też mieć różne składy, $(p_1 q_1)$ i $(p_2 q_2)$, gdzie $p_1 + q_1 = p_2 + q_2$.
Jeśli ustalić porządek drugiej talii i liczyć ułożenia pierwszej, to wielomian trafień wynosi^[ [[riordan1978|Riordan (1978)]], zadanie 16, s. 191 ]
$$
A(t) = \sum_k {p_2 \choose k} {q_2 \choose p_1 - k} t^{q_2 - p_1 + 2k},
$$
gdzie $k$ to liczba kart $a$ pierwszej talii leżących na pozycjach kart $a$ drugiej.

%% Sprawdzone numerycznie: (20) na 30 losowych składach dwóch talii (z uzupełnianiem krótszej, do 7 kart) przez porównanie z przeglądem wszystkich ułożeń; S_2, S_2^2 i N_22(t) (także przeglądem ułożeń); obie postacie N_pq(t) przeglądem ułożeń dla p + q ≤ 7; tabela A_pq, symetria i rekurencja dla p, q ≤ 7; obie tożsamości z przykładu 6(c) dla p, q ≤ 5. Błędów nie znaleziono. %%
%% Dopisane (nie ma ich u Riordana): uwaga o rozróżnialnych kartach drugiej talii; dokładne prawdopodobieństwa braku dopasowań dla zwykłej talii (według wartości 0,0162327…, według koloru 3,792…·10^(−7); sprawdzone, że suma współczynników wielomianu trafień to 52!) i średnie 4 i 13; uzasadnienie liczby p! q! C(p, k) C(q, p − k). Wynik 0,016233 to prawdopodobieństwo wygranej w pasjansie „frustracja” (frustration solitaire), policzone przez Doyle'a, Grinsteada i Snella zasadą włączeń i wyłączeń: https://arxiv.org/abs/math/0703900. Wykładnik t^(p+q−2k) w drugiej postaci N_pq(t) wynika z pierwszej przez podstawienie k ↦ p − k. %%
%% Przy dopasowaniach w więcej niż dwóch taliach Riordan odsyła do zadania 3.9. Terminologia: match – dopasowanie; specification of the deck – skład talii. %%

## Przybliżenia

Dla długich talii dokładne zliczanie dopasowań trwa bardzo długo, więc przydają się przybliżenia^[ [[riordan1978|Riordan (1978)]], s. 176–177 ].
Wieżomian jest funkcją tworzącą [[wiezomiany#Momenty silniowe|momentów silniowych]] (albo dwumianowych) rozkładu prawdopodobieństwa $N_n(t)/N_n(1)$ liczby trafień.
Momenty te można więc wyznaczyć z wieżomianu, a rozkład przybliżony dobrać tak, by zgadzało się z nimi tyle momentów, ile trzeba.

### Momenty dwumianowe

Wieżomian prostokąta ze [[wiezomiany#Szachownice prostokątne|wzoru (10)]] można zapisać symbolicznie jako
$$
R_{n,m}(x) = e^{xA}, \qquad A^k \equiv A_k = n^{\underline{k}} m^{\underline{k}},
$$
gdzie $A_k = 0$ dla $k > \min(m, n)$, a po rozwinięciu potęgę $A^k$ zastępuje się przez $A_k$.
Dla talii o składach $(n_1, \ldots, n_s)$ i $(m_1, \ldots, m_s)$ wzór (20) daje
$$
R(x) = e^{x(a_1 + a_2 + \ldots + a_s)}, \qquad a_i^k \equiv a_{ik} = n_i^{\underline{k}} m_i^{\underline{k}},
$$
przy czym każdy z symboli $a_i$ rozwija się osobno.
Niech $n = n_1 + \ldots + n_s = m_1 + \ldots + m_s$, a $B_k = \mathbb{E} {X \choose k}$ oznacza $k$-ty moment dwumianowy liczby dopasowań $X$, czyli jej $k$-ty moment silniowy podzielony przez $k!$.
Ponieważ $r_k = n^{\underline{k}} B_k$,
$$
k! \, r_k = k! \, n^{\underline{k}} B_k = (a_1 + a_2 + \ldots + a_s)^k, \qquad a_i^k \equiv n_i^{\underline{k}} m_i^{\underline{k}}. \tag{21}
$$
W szczególności
$$
\begin{aligned}
n B_1 &= n_1 m_1 + n_2 m_2 + \ldots + n_s m_s, \\
2n(n-1) B_2 &= n_1^{\underline{2}} m_1^{\underline{2}} + \ldots + n_s^{\underline{2}} m_s^{\underline{2}} + 2 \sum_{i < j} n_i m_i n_j m_j.
\end{aligned}
$$
Wyższe momenty są coraz bardziej złożone i Riordan radzi upraszczać wzór (21) dopiero w konkretnych przypadkach.

### Talie o jednakowych liczbach kart

Niech obie talie mają skład $(a^s)$: $s$ rodzajów kart po $a$ kart każdego rodzaju, razem $n = as$^[ [[riordan1978|Riordan (1978)]], przykład 7, s. 177–178 ].
Wtedy
$$
R(x) = [S_a(x)]^s = \big(e^{bx}\big)^s, \qquad b_k = \big(a^{\underline{k}}\big)^2,
$$
i (zadanie 2.22 u Riordana)
$$
k! \, n^{\underline{k}} B_k = Y_k(f b_1, f b_2, \ldots, f b_k), \qquad f^j \equiv s^{\underline{j}},
$$
gdzie $Y_k$ to zupełny wielomian Bella, a po rozwinięciu potęgę $f^j$ zastępuje się przez $s^{\underline{j}}$.
Wynika to z rozwinięcia $[1 + g(x)]^s = \sum_j s^{\underline{j}} g(x)^j / j!$, w którym $g(x) = S_a(x) - 1$.
W szczególności
$$
n B_1 = s a^2 = na, \qquad 2n(n-1) B_2 = s \big(a(a-1)\big)^2 + s(s-1) a^4 = n(n-1) a^2 - n a^{\underline{2}}.
$$

Widać stąd, że głównym składnikiem $B_k$ jest $a^k / k!$.
Gdyby $B_k$ było równe dokładnie $a^k / k!$, to ze wzoru (2.32) Riordana
$$
p_j = \sum_{k \ge 0} (-1)^k {k+j \choose k} B_{j+k},
$$
gdzie $p_j = N_{n,j} / n!$ to prawdopodobieństwo $j$ dopasowań, wyszłoby $p_j = e^{-a} a^j / j!$, czyli rozkład Poissona.
To sugeruje poprawienie rozkładu Poissona za pomocą rozwinięcia momentów dwumianowych
$$
k! \, B_k = A_{k0} + \frac{A_{k1}}{n} + \frac{A_{k2}}{n(n-1)} + \ldots,
$$
w którym $A_{ki}$ zależą od $a$ i $k$, ale nie od $n$.

Pierwsze składniki zupełnego wielomianu Bella to
$$
Y_k(f b_1, \ldots, f b_k) = f_k b_1^k + {k \choose 2} f_{k-1} b_2 b_1^{k-2} + \left[ {k \choose 3} b_3 b_1 + 3 {k \choose 4} b_2^2 \right] f_{k-2} b_1^{k-4} + \ldots,
$$
gdzie $f_j = s^{\underline{j}}$.
Niech $(n)_{k,a} = n(n-a) \cdots \big(n - (k-1)a\big)$.
Wtedy
$$
k! \, n^{\underline{k}} B_k = a^k (n)_{k,a} + {k \choose 2} a^{k-1} (a-1)^2 (n)_{k-1,a} + \left[ {k \choose 3} a^{k-2} (a-1)^2 (a-2)^2 + 3 {k \choose 4} a^{k-2} (a-1)^4 \right] (n)_{k-2,a} + \ldots,
$$
a po przejściu do zwykłych potęg ubywających (zadanie 2.23 u Riordana)
$$
k! \, n^{\underline{k}} B_k = a^k n^{\underline{k}} + a^{k-1} (1-a) {k \choose 2} (n-1)^{\underline{k-1}} + A_{k2} (n-2)^{\underline{k-2}} + \ldots,
$$
gdzie
$$
A_{k2} = a^{k-2} \left[ a(1-a) {k \choose 2} + 2(a-1)(a-2) {k \choose 3} + 3(a-1)^2 {k \choose 4} \right].
$$
Po podstawieniu tego rozwinięcia do wzoru (2.32) dostaje się
$$
p_j = \frac{N_{n,j}}{n!} = \frac{e^{-a} a^j}{j!} \left[ 1 + \frac{(a-1)\big(j - (j-a)^2\big)}{2a(n-1)} + \frac{(a-1) f_2(a, j)}{24 a^2 n(n-1)} + \ldots \right],
$$
gdzie
$$
\begin{aligned}
f_2(a, j) = {} & 8(a-2) \big[ j^{\underline{3}} - 3a j^{\underline{2}} + 3a^2 j - a^3 \big] \\
& + 3(a-1) \big[ j^{\underline{4}} - 4a j^{\underline{3}} + 6a^2 j^{\underline{2}} - 4a^3 j + a^4 \big].
\end{aligned}
$$
Riordan zaznacza, że to ulepszenie wzoru Cattanea, rozwiniętego w potęgach $n^{-1}$^[ P. Cattaneo, *Sul problema delle concordanze*, Inst. Veneto Sci. Lett. Arti, parte II, Cl. Sci. Mat. Nat., 101 (1942), s. 89–104; za [[riordan1978|Riordan (1978)]], s. 178 i bibliografia rozdziału 7, poz. 2 ].

### Jak dobre jest to przybliżenie

Przy dopasowywaniu zwykłej talii według wartości ($a = 4$, $s = 13$, $n = 52$) prawdopodobieństwo braku dopasowań wynosi:

| | $p_0$ |
|---|---|
| rozkład Poissona, $e^{-4}$ | $0{,}018316$ |
| z pierwszą poprawką | $0{,}016161$ |
| z drugą poprawką | $0{,}016230$ |
| dokładnie | $0{,}016233$ |

Z dwiema poprawkami także $p_1, \ldots, p_4$ różnią się od dokładnych wartości o mniej niż $2 \cdot 10^{-5}$.
Przy dopasowywaniu według koloru ($a = 13$, $s = 4$) przybliżenie zawodzi: kolejne poprawki nie maleją, a już pierwsza daje ujemne „prawdopodobieństwo” $p_0$.

## Po dwie karty każdego rodzaju

Niech obie talie mają skład $(2^m)$, czyli $m$ rodzajów po dwie karty, razem $n = 2m$^[ [[riordan1978|Riordan (1978)]], zadanie 7, s. 186 ].
Wieżomianem jest $S_2^m(x) = (1 + 4x + 2x^2)^m$, a wielomian trafień zapisuje się jako $A_{2m}(t) = 2^m a_m(t)$, gdzie $a_m(t)$ zlicza ułożenia drugiej talii według liczby dopasowań:
$$
a_1(t) = t^2, \qquad a_2(t) = 1 + 4t^2 + t^4, \qquad a_3(t) = 10 + 24t + 27t^2 + 16t^3 + 12t^4 + t^6.
$$
Rachunek symboliczny daje^[ [[riordan1978|Riordan (1978)]], zadanie 8, s. 186–187 ]
$$
A_{2m}(t) = \big[E^2 + 4E(t-1) + 2(t-1)^2\big]^m \, 0!,
$$
a stąd rekurencję
$$
a_m(t) = m(2m-1) \, a_{m-1}(t) + 2m(m-1)(1-t)^2 a_{m-2}(t) + (2m-1+t)(t-1)^{2m-1}.
$$
Ułożeń jest $a_m(1) = (2m)!/2^m$, średnia liczba dopasowań wynosi $2$, a drugi moment silniowy $(8m-6)/(2m-1)$.
Momenty dwumianowe $B_k(m)$ spełniają
$$
(2m-1)(k+1) \, B_{k+1}(m) = 2(2m-1-k) \, B_k(m-1) + 2 B_{k-1}(m-1),
$$
więc dla dużych $m$ jest $B_k(m) \sim 2^k / k!$: liczba dopasowań ma w granicy rozkład Poissona o średniej $2$, zgodnie z [[#Talie o jednakowych liczbach kart|przybliżeniem]] dla $a = 2$.

Dla $t = 0$ dostaje się liczby ułożeń bez dopasowań, $a_m(0) = 0, 1, 10, 297, 13756, 925705$ dla $m = 1, \ldots, 6$.
Ten sam wieżomian ma plansza złożona z obu przekątnych kwadratu o boku $2m$, więc $A_{2m}(0) = 2^m a_m(0)$ to liczba [[permutacje-z-ograniczeniami#Dwie przekątne|permutacji omijających obie przekątne]].

## Trzy rodzaje kart

Dla dwóch talii o składzie $(ppp)$ niech $B_p(t) = \sum_k B_{pk} t^k$ będzie wielomianem trafień podzielonym przez $(p!)^3$, czyli wielomianem zliczającym ułożenia drugiej talii według liczby dopasowań^[ [[riordan1978|Riordan (1978)]], zadanie 20, s. 193 ].
Wtedy
$$
\begin{aligned}
B_{p0} &= \sum_k {p \choose k}^3, \\
B_{p1} &= 3p \sum_k {p \choose k+1} {p \choose k} {p-1 \choose k}, \\
B_{p2} &= 3 {p \choose 2} \sum_k {p \choose k+2} {p \choose k} {p-2 \choose k} + 3p^2 \sum_k {p \choose k+1} {p-1 \choose k+1} {p-1 \choose k}, \\
B_{p3} &= 3 {p \choose 3} \sum_k {p \choose k+3} {p \choose k} {p-3 \choose k} + 6p {p \choose 2} \sum_k {p \choose k+1} {p-1 \choose k+2} {p-2 \choose k} + p^3 \sum_k {p-1 \choose k}^3.
\end{aligned}
$$
Wzór na $B_{p0}$ pochodzi od MacMahona; liczby $\sum_k {p \choose k}^3$ nazywa się dziś liczbami Franela.

| $p$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $B_{p0}$ | 2 | 10 | 56 | 346 | 2252 |
| $B_{p1}$ | 3 | 24 | 216 | 1824 | 15150 |
| $B_{p2}$ | 0 | 27 | 378 | 4536 | 48600 |
| $B_{p3}$ | 1 | 16 | 435 | 7136 | 99350 |

Riordan podaje też rekurencje dla wielomianów trafień talii o składzie $(pq \ldots w)$, a w szczególności $(ppp)$^[ [[riordan1978|Riordan (1978)]], zadania 18 i 19, s. 192 ].

## Prawie wszystkie dopasowania

Dla talii o składzie $(a^s)$ łatwo policzyć ułożenia, w których prawie wszystkie karty są dopasowane^[ [[riordan1978|Riordan (1978)]], zadanie 17, s. 191–192 ].
Wieżomian kwadratu można zapisać jako $S_a(x) = x^a a! \exp(c x^{-1})$, gdzie $c^k = c_k = {a \choose k}$.
Wtedy $[S_a(x)]^s = x^{as} (a!)^s \exp\big(c(s) x^{-1}\big)$, gdzie $c^k(s) = c_k(s)$, i wielomian trafień wynosi
$$
N(t, a^s) = (a!)^s \sum_{k=0}^{as} c_k(s) (t-1)^{as-k} = (a!)^s \sum_k A_k t^k.
$$
Z $c_0(s) = 1$, $c_1(s) = as$, $c_2(s) = s {a \choose 2} + s(s-1) a^2$ i dalszych wartości wynika
$$
A_{as} = 1, \quad A_{as-1} = 0, \quad A_{as-2} = a^2 {s \choose 2}, \quad A_{as-3} = 2a^3 {s \choose 3}, \quad A_{as-4} = {a \choose 2}^2 {s \choose 2} + 6a^2 {a \choose 2} {s \choose 3} + 9a^4 {s \choose 4}.
$$
Na przykład $A_{as-2}$ zlicza ułożenia powstałe przez zamianę miejscami dwóch kart różnych rodzajów: rodzaje można wybrać na ${s \choose 2}$ sposobów, a karty na $a^2$.

%% Sprawdzone numerycznie: (21), nB_1 i 2n(n − 1)B_2 na 40 losowych składach dwóch talii (B_k liczone z dokładnego rozkładu z twierdzenia 1); w przykładzie 7 wzór z wielomianami Bella dla a, s ≤ 4 oraz B_1 i B_2; pierwsze trzy składniki Y_k dla k ≤ 10; oba rozwinięcia k! n^(k) B_k i A_k2 dla 2 ≤ a ≤ 6, 3 ≤ k ≤ 8 (reszta jest stopnia co najwyżej k − 3 względem n); przybliżenie p_j dla składów (a^s) z a = 2, 3, 4 i n do 320: przy podwajaniu n błąd samego rozkładu Poissona maleje około 2 razy, z pierwszą poprawką około 4 razy, z drugą około 8 razy, czyli jak O(1/n), O(1/n²) i O(1/n³). %%
%% Błąd w książce: w rozwinięciu względem (n)_(k,a) na s. 178 przy C(k, 3) stoi a^(k−1)(a − 1)²(a − 2)²; poprawnie a^(k−2)(a − 1)²(a − 2)² (wersja z a^(k−1) zostawia resztę stopnia k − 2; A_k2, które Riordan z tego wyprowadza, jest już poprawne). Do sprawdzenia w egzemplarzu, bo odczytane ze skanu. %%
%% Dopisane (nie ma ich u Riordana): uzasadnienie wzoru z wielomianami Bella przez [1 + g(x)]^s; tabela dla zwykłej talii i uwaga o dopasowywaniu według koloru (według koloru: p_0 dokładnie 3,79·10^(−7), Poisson 2,26·10^(−6), z pierwszą poprawką −1,20·10^(−6), z drugą 9,09·10^(−7)). Oznaczenia: Riordan pisze (n)_k na potęgę ubywającą, tu n^(k) z podkreśleniem; (n)_(k,a) zostawione jak u Riordana. Cattaneo to u Riordana pozycja 2 bibliografii rozdziału 7; odwołania do rozdziału 2: zadania 2.22 i 2.23 oraz wzór (2.32). %%
%% Odsyłacz do Cattanea podany za bibliografią rozdziału 7 u Riordana, nie sprawdzony w oryginale. %%
%% Zadania do rozdziału 7, sprawdzone numerycznie: 7 (a_1–a_3, także przeglądem ułożeń dla m = 2; obie rekurencje z części (b)); 8 (e_n = (E − 2)^n 0! = 1, −1, 2, −2, 8, 8, 112, 656, …, funkcja tworząca e^(−2u)/(1 − u), wszystkie wzory z (a) i (b); w (c) a_m(1) = (2m)!/2^m, a'_m(1) = 2a_m(1), a''_m(1) = 2m a_(m−1)(1) + 2m(2m − 2)a'_(m−1)(1) i oba momenty; w (d) rekurencja dla B_k(m) dla m ≤ 8; B_k(8) = 1; 2; 1,93; 1,20; 0,54 wobec 2^k/k! = 1; 2; 2; 1,33; 0,67); 15 (wszystkie trzy relacje dla pochodnych, rekurencja i wzór z wielomianami Legendre'a dla p ≤ 11); 16 przeglądem ułożeń dla p_1, q_1 ≤ 3; 17 (postać S_a, c_k(s), wzór na N(t, a^s) i A_(as) … A_(as−5) dla a ≤ 3, s ≤ 6); 18 (przypadki szczególne (pq) i (pqr) dla p, q ≤ 4, r ≤ 2); 19 (obie zależności dla p ≤ 4); 20 (wzory na B_(p0) … B_(p3) i cała tabela; dla p = 2 także przeglądem ułożeń). Błąd w książce: w zadaniu 17 na s. 192, we wzorze na A_(as−6), przy C(s, 4) stoi [190a²C(a, 2)² − 8a³C(a, 3)]; poprawnie [190a²C(a, 2)² − 8a³C(a, 2)] (wersja z C(a, 3) daje na przykład dla a = 2, s = 4 liczbę 800 zamiast 736; reszta wzoru się zgadza). Do sprawdzenia w egzemplarzu, bo odczytane ze skanu. Dopisane (nie ma ich u Riordana): uwaga, że B_p0 to liczby Franela, związek zadań 7 i 9 (ten sam wieżomian), interpretacja A_(as−2) i k w zadaniu 16. Terminologia: Riordan nazywa w zadaniu 8 liczby d_n „displacement numbers”. %%
