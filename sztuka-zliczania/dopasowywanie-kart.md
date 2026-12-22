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
Riordan pisze, że bezpośredni rachunek jest w obu przypadkach prosty, ale żmudny, i zwykle zastępuje się go przybliżeniami.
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

%% Sprawdzone numerycznie: (20) na 30 losowych składach dwóch talii (z uzupełnianiem krótszej, do 7 kart) przez porównanie z przeglądem wszystkich ułożeń; S_2, S_2^2 i N_22(t) (także przeglądem ułożeń); obie postacie N_pq(t) przeglądem ułożeń dla p + q ≤ 7; tabela A_pq, symetria i rekurencja dla p, q ≤ 7; obie tożsamości z przykładu 6(c) dla p, q ≤ 5. Błędów nie znaleziono. %%
%% Dopisane (nie ma ich u Riordana): uwaga o rozróżnialnych kartach drugiej talii; dokładne prawdopodobieństwa braku dopasowań dla zwykłej talii (według wartości 0,0162327…, według koloru 3,792…·10^(−7); sprawdzone, że suma współczynników wielomianu trafień to 52!) i średnie 4 i 13; uzasadnienie liczby p! q! C(p, k) C(q, p − k). Wynik 0,016233 to prawdopodobieństwo wygranej w pasjansie „frustracja” (frustration solitaire), policzone przez Doyle'a, Grinsteada i Snella zasadą włączeń i wyłączeń: https://arxiv.org/abs/math/0703900. Wykładnik t^(p+q−2k) w drugiej postaci N_pq(t) wynika z pierwszej przez podstawienie k ↦ p − k. %%
%% Przy dopasowaniach w więcej niż dwóch taliach Riordan odsyła do zadania 3.9. Terminologia: match – dopasowanie; specification of the deck – skład talii. %%
