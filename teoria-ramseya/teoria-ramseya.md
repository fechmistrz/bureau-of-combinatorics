# Teoria Ramseya

**Teoria Ramseya** bada, jak duży musi być graf, by dowolne pokolorowanie jego krawędzi zawierało podgraf pełny jednego koloru.

## Twierdzenie Ramseya dla grafów

W grafie pełnym na sześciu wierzchołkach z krawędziami w dwóch kolorach jest czerwony albo niebieski trójkąt (Neugebauer, s. 177).

Dla każdej pary liczb naturalnych $s, t \ge 2$ istnieje takie $r$, że każde 2-kolorowanie krawędzi grafu $K_r$ ma podgraf pełny $K_s$ w pierwszym kolorze lub podgraf pełny $K_t$ w drugim (Neugebauer, s. 178).
Najmniejsze takie $r$ oznacza się $R(s, t)$ i nazywa liczbą Ramseya.

Liczby Ramseya spełniają nierówność
$$
R(a, b) \le R(a-1, b) + R(a, b-1)
$$
dla $a, b \ge 3$ (Neugebauer, s. 179), a stąd wynika oszacowanie przez [[wspolczynniki-dwumianowe|współczynnik dwumianowy]]
$$
R(s, t) \le {s + t - 2 \choose s - 1}
$$
dla $s, t \ge 3$ (Neugebauer, s. 180).

Patrz też Lovász^[ [[lovasz1993|Lovász, Combinatorial Problems and Exercises]], s. 98–103 ].

%% W LaTeXu fakty z Neugebauera (s. 177–180) były wypisane skrótowo, bez klucza bibliograficznego, np. „dla każdej pary naturalnych s, t >= 2 istnieje r, że każde 2-kolorowanie krawędzi K_r ma podgraf pełny Ks lub Kt jednego lub drugiego koloru”; sformułowanie z kolorami (K_s w pierwszym, K_t w drugim) jest standardową wersją tego zdania. Definicja liczby R(s,t) i warunek a, b >= 3 w pierwszej nierówności zostały dopisane, żeby nierówności miały sens. Fakty sprawdzone: K_6 (każde z 2^15 kolorowań ma jednokolorowy trójkąt) i K_5 (istnieje kolorowanie bez); obie nierówności zgadzają się ze znanymi wartościami R(3,3)=6, R(3,4)=9, R(3,5)=14, R(4,4)=18, R(4,5)=25 i innymi. %%

## Oszacowanie przez współczynnik dwumianowy

Udowodnić, że każdy graf na ${k+l \choose k}$ wierzchołkach zawiera podgraf zupełny na $k + 1$ wierzchołkach lub zbiór niezależny na $l + 1$ wierzchołkach.

%% Etykieta w LaTeXu: lovasz_14_1a. Zadanie jest równoważne nierówności R(k+1, l+1) <= C(k+l, k) z poprzedniej sekcji. %%

## Kolorowania wielokolorowe

Niech $a_1, \ldots, a_k \ge 1$ będą liczbami całkowitymi dla $k \ge 2$.
Udowodnić, że istnieje najmniejsza liczba naturalna $n$ (zależna od $a_i$ oraz $k$) taka, że jeśli weźmie się dowolne $k$-kolorowanie krawędzi grafu $K_n$, to będzie istnieć $1 \le i \le k$ oraz podgraf zupełny na $a_i$ wierzchołkach, którego krawędzie mają kolor $i$.

%% Etykieta w LaTeXu: lovasz_14_1b. W LaTeXu było „i \le i \le k” (literówka, powinno być 1 \le i \le k) oraz „zupełny a_i-graf”; poprawione. %%

## Liczby Ramseya dla trójkątów

Udowodnić, że
$$
R_k(3) := R_k(3, 3, \ldots, 3) \le \lfloor e \cdot k! \rfloor + 1
$$
z równością dokładnie dla $k = 2, 3$.
Zadanie to jest też u Neugebauera (s. 181).

%% Etykieta w LaTeXu: lovasz_14_2a. Sprawdzone: dla k = 2, 3 prawa strona to 6 i 17 (R_2(3) = 6, R_3(3) = 17), dla k = 4 to 66, a znane R_4(3) <= 62, więc równości nie ma. %%

## W przygotowaniu

- Lemat Königa w spójnym, lokalnie skończonym grafie nieskończonym.

%% TODO (źródła): brakuje notatki w zrodla/ i wpisu w bibliografia.bib dla książki Neugebauera (strony 177–181; w LaTeXu nie było klucza), więc w tekście jest tylko „Neugebauer, s. …”. %%

%% TODO: https://en.wikipedia.org/wiki/Ramsey_theory %%