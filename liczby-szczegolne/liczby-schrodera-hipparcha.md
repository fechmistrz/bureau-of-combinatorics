# Liczby Schrödera–Hipparcha

**Liczba Schrödera–Hipparcha** $s_n$, nazywana też **małą liczbą Schrödera**, to liczba sposobów, na jakie można rozciąć $(n+1)$-kąt wypukły na mniejsze wielokąty nieprzecinającymi się przekątnymi (można też nie ciąć go wcale); przyjmuje się $s_1 = 1$.
Początkowe wartości (dla $n \ge 1$) to $1, 1, 3, 11, 45, 197, 903, 4279, 20793, 103049, \ldots$ ([A001003](https://oeis.org/A001003) w OEIS).
Jeśli wymagać, żeby wszystkie części były trójkątami, zamiast nich pojawiają się [[liczby-catalana|liczby Catalana]].

Na przykład $s_3 = 3$, bo czworokąt można zostawić w całości albo przeciąć jedną z dwóch przekątnych.

## Inne wystąpienia

- Drzew płaskich o $n$ liściach, w których każdy wierzchołek wewnętrzny ma co najmniej dwoje dzieci, jest $s_n$.
- Sposobów wstawienia nawiasów do ciągu $n$ symboli tak, by każda para nawiasów obejmowała co najmniej dwa symbole lub wyrażenia w nawiasach, ale żadna nie obejmowała całego ciągu, jest $s_n$. Dla $n = 3$ są to $abc$, $(ab)c$ i $a(bc)$.
- Ścian wszystkich wymiarów (razem z całą bryłą, ale bez ściany pustej) asocjahedronu $K_n$, który ma wymiar $n - 2$, jest $s_n$. Na przykład $K_4$ to pięciokąt: ma pięć wierzchołków, pięć boków i jedno wnętrze, razem $11 = s_4$.
- Ciągów długości $2n$, w których każda z liczb $1, 2, \ldots, n$ występuje dwa razy, pierwsze wystąpienia są ustawione rosnąco i które unikają wzorców $12312$ oraz $121323$, jest $s_{n+1}$.

Pierwsze trzy obiekty łączy prosta bijekcja.
Podziałowi wielokąta odpowiada drzewo do niego dualne: jeden wyróżniony bok to korzeń, pozostałe $n$ boków to liście, a części podziału to wierzchołki wewnętrzne.
Liście drzewa są symbolami, a wierzchołki wewnętrzne inne niż korzeń parami nawiasów.

%% Sprawdzone zliczaniem: podziały wielokąta (n ≤ 7), drzewa (n ≤ 10), ciągi unikające wzorców (n ≤ 5: 1, 3, 11, 45, 197). Angielska Wikipedia, z której pochodzi ta lista, miesza dwie numeracje: przy wielokątach i nawiasach n-ta liczba to s_n, a przy asocjahedronach i we wzorze z liczbami Narayany s_{n+1}. Tu wszędzie jest numeracja z wielokątów. %%

## Funkcja tworząca i rekurencja

Niech $S(z) = \sum_{n \ge 1} s_n z^n$.
Drzewo jest albo pojedynczym liściem, albo korzeniem z ciągiem co najmniej dwóch poddrzew, więc
$$
S(z) = z + \frac{S(z)^2}{1 - S(z)}, \qquad \text{skąd} \qquad S(z) = \frac{1 + z - \sqrt{1 - 6z + z^2}}{4}.
$$
Znak przed pierwiastkiem wynika z warunku $S(0) = 0$.

Dla $n \ge 3$ zachodzi rekurencja
$$
n s_n = (6n - 9) s_{n-1} - (n-3) s_{n-2}.
$$
Stanley^[ [[stanley1997|Stanley (1997)]] ] wyprowadza ją z funkcji tworzącej, a Foata i Zeilberger^[ [[foatazeilberger1997|Foata, Zeilberger (1997)]] ] podają dowód kombinatoryczny.

%% Funkcja tworząca (dopisana, nie było jej w starych notatkach) i rekurencja sprawdzone dla n ≤ 12. %%

## Związek z liczbami Narayany

**Liczby Narayany** to
$$
N(n, i) = \frac 1 n {n \choose i} {n \choose i-1}, \qquad 1 \le i \le n.
$$
Suma $\sum_{i=1}^n N(n, i) k^{i-1}$ dla $k = 1$ jest równa [[liczby-catalana|liczbie Catalana]] $c_n$, a dla $k = 2$ liczbie Schrödera–Hipparcha:
$$
s_{n+1} = \sum_{i=1}^n N(n, i) \, 2^{i-1}.
$$

%% Sprawdzone dla n ≤ 10. %%

## Duże liczby Schrödera

**Duże liczby Schrödera** to $S_0 = 1$ oraz $S_n = 2 s_{n+1}$ dla $n \ge 1$, czyli kolejno $1, 2, 6, 22, 90, 394, 1806, \ldots$ ([A006318](https://oeis.org/A006318) w OEIS).
Zliczają między innymi:

- ścieżki z punktu $(0, 0)$ do $(n, n)$, które nie wychodzą nad przekątną i składają się z kroków $(1, 0)$, $(0, 1)$ i $(1, 1)$;
- podziały prostokąta na $n+1$ mniejszych prostokątów kolejnymi cięciami od brzegu do brzegu;
- nawiasowania ciągu $n + 1$ symboli (dla $n \ge 1$), w których wolno też objąć nawiasami cały ciąg.

Drugi punkt wyjaśnia, skąd bierze się dwójka: kolejne poziomy drzewa opisują na przemian cięcia pionowe i poziome, a kierunek pierwszego z nich można wybrać na dwa sposoby.

%% Ścieżki sprawdzone zliczaniem dla n ≤ 8. Podziały prostokąta utożsamia się, gdy opisuje je to samo drzewo cięć (ważny jest układ, nie wymiary); wyjaśnienie dwójki dopisane. %%

## Historia

Plutarch opisuje spór Chryzypa (III wiek p.n.e.) z Hipparchem (II wiek p.n.e.) o liczbę zdań złożonych, które można zbudować z dziesięciu zdań prostych.
Chryzyp twierdził, że jest ich ponad milion, a Hipparch podał liczby $103\,049$ (dla zdań twierdzących) i $310\,952$ (dla przeczących).
Nikt nie wiedział, co one znaczą, aż w 1994 roku David Hough zauważył, że $103\,049 = s_{10}$^[ [[stanley1997|Stanley (1997)]] ].

Druga liczba także nie jest przypadkowa, bo różni się tylko o dwa od średniej
$$
\frac{s_{10} + s_{11}}{2} = \frac{103\,049 + 518\,859}{2} = 310\,954.
$$
Według Acerbiego^[ [[acerbi2003|Acerbi (2003)]] ] ma zliczać nawiasowania dziesięciu zdań razem z przeczeniem.
Bobzien^[ [[bobzien2011|Bobzien (2011)]] ] broni natomiast Chryzypa: Hipparch dobrze policzył nawiasowania, ale źle zrozumiał logikę stoików.

Do nowożytnej matematyki zliczanie nawiasowań wprowadził Ernst Schröder w 1870 roku^[ [[schroder1870|Schröder (1870)]] ].

%% Wartości zależą od odczytu rękopisu: niektóre wydania mają 101 049 zamiast 103 049. Na 310 954 zwrócili uwagę L. Habsieger, M. Kazarian i S. Lando, On the Second Number of Plutarch, „American Mathematical Monthly” 105 (1998), s. 446. Źródło całej notatki: https://en.wikipedia.org/wiki/Schröder–Hipparchus_number (stan z 2025-02-16). %%

## W przygotowaniu

- [Liczby Delannoya](https://en.wikipedia.org/wiki/Delannoy_number).
