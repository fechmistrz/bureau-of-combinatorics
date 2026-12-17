# Partycje

**Partycją** albo **podziałem** dodatniej liczby naturalnej $n$ nazywa się kolekcję dodatnich liczb naturalnych, których suma wynosi $n$; te liczby to **składniki** partycji^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], definicja 10.1, s. 370 ].
Liczbę wszystkich partycji oznacza się $p(n)$, na przykład $p(4) = 5$, ponieważ
$$
4 = 3 + 1 = 2 + 2 = 2 + 1 + 1 = 1 + 1 + 1 + 1.
$$

Dla oszczędności miejsca niektórzy piszą $4 = 31 = 2_2 = 21_2 = 1_4$, jak Riordan^[ [[riordan1978|Riordan (1978)]], s. 107 ] (z indeksami górnymi zamiast dolnymi).
Wszystkie partycje liczb od 1 do 6, zapisane z wykładnikami, wypisuje przykład 10.1 u Charalambidesa^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 371 ].
Partycje można przedstawiać graficznie przy pomocy [[diagramy-ferrersa|diagramów Ferrersa]]; partycją sprzężoną do $532$ jest $3^221^2$.

Teoria partycji należy zarówno do kombinatoryki, jak i do teorii liczb.
Charalambides poświęcił jej dziesiąty rozdział swojej książki[^charalambides369].
Rekurencje i funkcje tworzące dla partycji o zadanej liczbie składników są w osobnej notatce: [[partycje-na-skladniki|Partycje na zadaną liczbę składników]].
Osobno opisane są też [[partycje-z-ograniczeniami|partycje z ograniczeniami na składniki]] i ich uniwersalna funkcja tworząca.
Wzory łączące nieskończone iloczyny z szeregami zebrano w notatce [[tozsamosci-partycji|Tożsamości związane z partycjami]].

%% TODO: zigzag graf MacMahona %%

## Kompozycje i podziały zbiorów

W partycji kolejność składników nie gra roli.
Inaczej jest w dodatnich rozwiązaniach równania $x_1 + x_2 + \ldots + x_k = n$, które są uporządkowane; takie rozkłady nazywa się [[kompozycje|kompozycjami]] (ang. *compositions*).
Dla ustalonego $k$ jest ich ${n-1 \choose k-1}$ (patrz [[zliczanie-funkcji|kule i pudełka]]), więc po zsumowaniu po $k$ okazuje się, że liczba $n$ ma $2^{n-1}$ kompozycji.
Dla $n = 4$ jest ich osiem, bo partycji $31$ odpowiadają dwie ($3+1$ i $1+3$), a partycji $21_2$ trzy ($2+1+1$, $1+2+1$ i $1+1+2$).

Rozmieszczanie nierozróżnialnych kul w nierozróżnialnych urnach to także zliczanie partycji.
Jeżeli urn jest $k$ i żadna nie może zostać pusta, rozmieszczenia $n$ kul odpowiadają partycjom $n$ na dokładnie $k$ składników, a jeżeli puste urny są dozwolone, partycjom na co najwyżej $k$ składników.

Partycji liczby nie należy mylić z podziałem zbioru^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], uwaga 10.1, s. 370–371 ].
Podział zbioru $n$-elementowego na $k$ niepustych bloków odpowiada rozmieszczeniu $n$ *rozróżnialnych* kul w $k$ nierozróżnialnych urnach, z których żadna nie zostaje pusta.
Takie podziały zliczają [[liczby-stirlinga|liczby Stirlinga]] drugiego rodzaju, a wszystkie podziały zbioru [[liczby-bella|liczby Bella]].

Partycje indeksują też współczynniki wielomianowe $\frac{n!}{x_1! x_2! \cdots x_k!}$, których wartość nie zależy od kolejności liczb $x_i$.
Jeżeli więc nie rozróżniać kolejności, to współczynników z $k \le r$ jest $P(n, r)$ rodzajów.
Suma $M(n)$ przedstawicieli, po jednym dla każdej partycji $n$, ma wykładniczą funkcję tworzącą
$$
\sum_{n=0}^\infty M(n) \frac{t^n}{n!} = \prod_{i=1}^\infty \frac{1}{1 - t^i / i!}
$$
(ćwiczenie 14^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 400 ]).

%% Charalambides, s. 369: w równaniu jest literówka (c_k zamiast x_k). Sprawdzone numerycznie: liczby kompozycji dla n ≤ 12, przykład dla n = 4 oraz odpowiedniość między urnami a partycjami dla n ≤ 8, k ≤ 5. %%

## Twierdzenie Eulera i uogólnienia

W 1748 roku [[leonhard-euler|Euler]] udowodnił nieoczywisty fakt: liczba podziałów liczby $r$ na różne składniki jest taka sama, jak liczba podziałów liczby $r$ na nieparzyste składniki.
Zob. też ćwiczenia 18 i 21 u Lovásza[^lovasz18] oraz u Aignera^[ [[aigner2007|Aigner, A course in enumeration]], s. 125 ].
Dowód przez funkcje tworzące to twierdzenie 10.4 u Charalambidesa^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 383–384 ].
Innym wynikiem Eulera o partycjach na różne składniki jest [[twierdzenie-o-liczbach-pieciokatnych|twierdzenie o liczbach pięciokątnych]].

Pierwsze znaczące uogólnienie podał ponad sto lat później [[james-glaisher|Glaisher]]^[ [[glaisher1883|Glaisher (1883)]] ]: dla liczb naturalnych $k$ i $n$ liczba podziałów $n$ takich, że każdy składnik pojawia się co najwyżej $k$ razy, jest równa liczbie podziałów $n$ takich, że żaden składnik nie dzieli się przez $k + 1$.

Różne wyniki podobne do twierdzenia Eulera niezwykle wyczerpująco przedstawia praca [[henry-alder|Aldera]]^[ [[alder1979|Alder (1979)]] ].

## Funkcja tworząca

Ciąg liczb $p(n)$, jak każdy inny, ma funkcję tworzącą:
$$
\begin{aligned}
\sum_{k=0}^\infty p(k) x^k &= \prod_{k=1}^\infty \frac{1}{1-x^k} \\
&= \sum_{k=0}^\infty x^k \prod_{i = 1}^k \frac{1}{1-x^i} \\
&= 1 + \sum_{k=1}^\infty \frac{x^{k^2}}{\prod_{i=1}^k (1-x^i)^2}.
\end{aligned}
$$
Druga z tych postaci grupuje partycje według liczby składników: wyraz o numerze $k$ to funkcja tworząca liczb partycji na [[partycje-na-skladniki|dokładnie tyle składników]].
Pierwszą Charalambides otrzymuje jako wniosek 10.2^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 375 ].
Druga to z kolei przypadek $x = 1$ jednej z [[tozsamosci-partycji#Dwie typowe q-tożsamości|typowych q-tożsamości]].
Wyprowadzenie trzeciej to ćwiczenie 9 u Charalambidesa^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 398–399 ]: wyraz o numerze $k$ liczy partycje, których [[diagramy-ferrersa|diagram Ferrersa]] zawiera największy kwadrat o boku $k$, nazywany kwadratem Durfeego.
Do samego wyliczania liczb $p(n)$ wygodna jest [[twierdzenie-o-liczbach-pieciokatnych#Rekurencja dla liczby partycji|rekurencja z twierdzenia o liczbach pięciokątnych]].
Wzór ten przepisano z ciągu [A000041](https://oeis.org/A000041) w bazie OEIS, a jego znalezienie jest ćwiczeniem u Lovásza[^lovasz18].

Funkcję tworzącą liczby wszystkich partycji można zapisać też jako iloczyn szeregów geometrycznych:
$$
P(z) = \left(\sum_{k=0}^\infty z^k\right) \cdot \left(\sum_{k=0}^\infty z^{2k}\right) \cdot \ldots = \prod_{k=1}^\infty \frac{1}{1-z^k}.
$$
Dowód pokazuje Riordan^[ [[riordan1978|Riordan (1978)]], s. 111 ].

Na podstawie tego wzoru można wywnioskować wiele innych, na przykład: niech $a_r$ oznacza liczbę partycji liczby $r$ na składniki $1$, $2$ lub $3$.
Wtedy funkcją tworzącą dla $a_r$ jest
$$
(1 + x + x^2 + \ldots)(1 + x^2 + x^4 + \ldots)(1 + x^3 + x^6 + \ldots) = \frac{1}{(1-x)(1-x^2)(1-x^3)}.
$$
Jeżeli nie dopuszcza się powtórzeń, funkcja tworząca to $(1+x)(1+x^2)(1+x^3)$.
Jak budować takie funkcje tworzące dla innych ograniczeń, opisuje notatka [[partycje-z-ograniczeniami|Partycje z ograniczeniami na składniki]].

Z postaci iloczynowej wynika jeszcze jedna rekurencja, łącząca $p(n)$ z sumą dzielników $\sigma(k)$ (ćwiczenie 23 u Charalambidesa^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 403 ]):
$$
n \, p(n) = \sum_{k=1}^n \sigma(k) \, p(n-k).
$$

## Partycje w potęgi dwójki i systemy liczbowe

Tożsamość
$$
\prod_{i=0}^{k-1} \left( 1 + t^{2^i} \right) = \sum_{n=0}^{2^k-1} t^n
$$
mówi, że każdą liczbę naturalną mniejszą od $2^k$ można na dokładnie jeden sposób przedstawić jako sumę różnych potęg dwójki, mniejszych od $2^k$; to jednoznaczność zapisu binarnego.
Analogiczny iloczyn $\prod_{i=1}^{k-1} (1 + t^{i!} + t^{2 \cdot i!} + \ldots + t^{i \cdot i!})$, równy $\sum_{n < k!} t^n$, daje jednoznaczność zapisu w systemie silniowym, czyli $n = \sum_i r_i \cdot i!$ z cyframi $0 \le r_i \le i$^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], ćwiczenia 10 i 12, s. 399–400 ].

Jeżeli potęgi dwójki wolno powtarzać, to dla $n \ge 2$ partycji o parzystej liczbie takich składników jest tyle samo, co partycji o nieparzystej liczbie^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], ćwiczenie 11, s. 399 ].

## Partycje par liczb

Zamiast liczb można rozkładać pary nieujemnych liczb całkowitych $(m, n)$ na sumy par różnych od $(0, 0)$, znów bez względu na kolejność.
Jeżeli $p_{m,n,k}$ oznacza liczbę takich partycji na $k$ składników, to
$$
\sum_{m, n, k \ge 0} p_{m,n,k} w^k t^m u^n = \prod_{(i, j) \neq (0, 0)} \frac{1}{1 - w t^i u^j}
$$
(ćwiczenie 24^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 403–404 ]).

%% Sprawdzone numerycznie (zliczanie partycji): p(4) = 5; partycja sprzężona do 532 to 3 3 2 1 1; twierdzenie Eulera dla r ≤ 40; twierdzenie Glaishera dla k ≤ 6, n ≤ 30; trzy postacie funkcji tworzącej p(n) dla n ≤ 30; funkcja tworząca dla składników 1, 2, 3; partycje doskonałe dla n = 7 oraz ich liczba równa liczbie uporządkowanych rozkładów n+1 na czynniki dla n ≤ 20. W LaTeXu było „sto lat później” (1748 → 1883 to ok. 135 lat). %%

## Partycje doskonałe

**Partycja doskonała** liczby $n$ to taka, której składniki sumują się do liczb $1, 2, \ldots, n$ na dokładnie jeden sposób.
Przykłady dla $n = 7$ to $41_3$, $421$, $2_31$, $1_7$.
Riordan^[ [[riordan1978|Riordan (1978)]], s. 124 ] pokazuje, że są w bijekcji z uporządkowanymi rozkładami $n+1$ na czynniki: $4 \cdot 2$, $2 \cdot 2 \cdot 2$, $2 \cdot 4$, $8$.
U Charalambidesa to ćwiczenie 15, oznaczone gwiazdką^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 401 ].

%% TODO: Charalambides, rozdział 11; wzór Faà di Bruno. %%

## Partycje płaszczyzny

W przygotowaniu.

%% Notatki z LaTeXa o wielomianach grafów (Aigner od s. 393, wielomian Tutte'a, twierdzenie BEST, Ising/Onsager) stały pod tą sekcją, ale należą do teorii grafów i zostały przeniesione do notatki teoria-grafow/teoria-grafow.md. %%

## Historia

Dzieje teorii partycji Charalambides streszcza w notach bibliograficznych^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], podrozdział 10.6 ].

Za Dicksonem^[ [[dickson1920|Dickson (1920)]] ] wywodzi on jej początki z listu [[gottfried-leibniz|Leibniza]] do [[johann-bernoulli|Johanna Bernoulliego]] i datuje ten list na 1669 rok.
Data ta nie może być poprawna, bo Bernoulli urodził się w 1667 roku.

Systematyczne badania zaczął [[leonhard-euler|Euler]].
Charalambides wskazuje tu rok 1746 i dwutomowe dzieło *Introductio in analysin infinitorum*^[ [[euler1748|Euler (1748)]] ], które ukazało się w 1748 roku.

[[fabian-franklin|Franklin]] w 1881 roku udowodnił kombinatorycznie [[twierdzenie-o-liczbach-pieciokatnych|twierdzenie o liczbach pięciokątnych]].
[[percy-macmahon|MacMahon]] obszernie omówił kombinatoryczną stronę partycji w dwutomowym traktacie^[ [[macmahon1915|MacMahon (1915)]], [[macmahon1916|MacMahon (1916)]] ].
Teorię wzbogacili też [[godfrey-hardy|Hardy]] i [[srinivasa-ramanujan|Ramanujan]]^[ [[hardyramanujan1917|Hardy, Ramanujan (1917)]], [[hardyramanujan1918|Hardy, Ramanujan (1918)]] ] oraz [[hans-rademacher|Rademacher]]^[ [[rademacher1937a|Rademacher (1937a)]], [[rademacher1937b|Rademacher (1937b)]], [[rademacher1940|Rademacher (1940)]], [[rademacher1943|Rademacher (1943)]] ].

%% List Leibniza: rok 1669 jest w książce; w innych opracowaniach (np. u Andrewsa) spotyka się rok 1674, ale źródła nie są zgodne co do adresata (Jacob albo Johann Bernoulli). Do sprawdzenia u Dicksona. %%

%% TODO (źródła): brakuje wpisów .bib i notatek w zrodla/ dla dickson1920, euler1748, macmahon1915, macmahon1916, hardyramanujan1917, hardyramanujan1918, rademacher1937a, rademacher1937b, rademacher1940, rademacher1943, comtet1974, andrews1976; pełne dane powinny być w spisie literatury u Charalambidesa. %%

## Ćwiczenia u Charalambidesa

Dziesiąty rozdział kończy 35 ćwiczeń^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], podrozdział 10.7, s. 396–409 ].
Ich najciekawsze wyniki trafiły do notatek tematycznych:

| Ćwiczenia | Temat | Gdzie |
|---|---|---|
| 1–2 | rekurencje dla $p(n, k)$ i $P(n, k)$ | [[partycje-na-skladniki]] |
| 3–8, 13 | ograniczenia na liczbę i wielkość składników | [[partycje-z-ograniczeniami]] |
| 9–12 | kwadrat Durfeego, potęgi dwójki, system silniowy | ta notatka |
| 14–15 | współczynniki wielomianowe, partycje doskonałe | ta notatka |
| 16–19 | kompozycje | [[kompozycje]] |
| 20 | oszacowania liczb $p(n, k)$ | [[partycje-na-skladniki]] |
| 21 | wnioski z tożsamości Gaussa-Jacobiego | [[tozsamosci-partycji]] |
| 22–24 | wagi, suma dzielników, partycje par | [[partycje-z-ograniczeniami]] i ta notatka |
| 25–35 | $q$-analogi | [[q-analogi]] |

W kilku ćwiczeniach wzory w książce mają błędy (między innymi 3, 19, 20 i 21); poprawne wersje są w tych notatkach.

## Literatura

- [[charalambides2002|Charalambides (2002)]], rozdział 10 (od s. 369)
- [[wilf1994|Wilf (1994)]], s. 100–102

Do dalszej lektury Charalambides poleca jeszcze:

- [[riordan1978|Riordan, An introduction to combinatorial analysis]] (pierwsze wydanie w 1958 roku)
- [[comtet1974|Comtet (1974)]]
- [[andrews1976|Andrews (1976)]]

%% TODO (osoby): brakuje notatek w osoby/ dla leonhard-euler, james-glaisher, henry-alder, godfrey-hardy, srinivasa-ramanujan, hans-rademacher, gottfried-leibniz, johann-bernoulli, fabian-franklin, percy-macmahon (linki są na razie czerwone). %%

[^charalambides369]: [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 369
[^lovasz18]: [[lovasz1993|Lovász, Combinatorial Problems and Exercises]], s. 18
