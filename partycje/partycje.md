# Partycje

**Partycją** albo **podziałem** dodatniej liczby naturalnej $n$ nazywa się kolekcję dodatnich liczb naturalnych, których suma wynosi $n$.
Liczbę wszystkich partycji oznacza się $p(n)$, na przykład $p(4) = 5$, ponieważ
$$
4 = 3 + 1 = 2 + 2 = 2 + 1 + 1 = 1 + 1 + 1 + 1.
$$

Dla oszczędności miejsca niektórzy piszą $4 = 31 = 2_2 = 21_2 = 1_4$, jak Riordan^[ [[riordan1978|Riordan (1978)]], s. 107 ] (z indeksami górnymi zamiast dolnymi).
Partycje można przedstawiać graficznie przy pomocy diagramów Ferrersa; partycją sprzężoną do $532$ jest $3^221^2$.

%% TODO: zigzag graf MacMahona %%

## Twierdzenie Eulera i uogólnienia

Pionierem w badaniu podziałów liczb był [[leonhard-euler|Euler]], który w 1748 roku udowodnił nieoczywisty fakt: liczba podziałów liczby $r$ na różne składniki jest taka sama, jak liczba podziałów liczby $r$ na nieparzyste składniki.
Zob. też ćwiczenia 18 i 21 u Lovásza[^lovasz18] oraz u Aignera^[ [[aigner2007|Aigner, A course in enumeration]], s. 125 ].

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

%% Sprawdzone numerycznie (zliczanie partycji): p(4) = 5; partycja sprzężona do 532 to 3 3 2 1 1; twierdzenie Eulera dla r ≤ 40; twierdzenie Glaishera dla k ≤ 6, n ≤ 30; trzy postacie funkcji tworzącej p(n) dla n ≤ 30; funkcja tworząca dla składników 1, 2, 3; partycje doskonałe dla n = 7 oraz ich liczba równa liczbie uporządkowanych rozkładów n+1 na czynniki dla n ≤ 20. W LaTeXu było „sto lat później” (1748 → 1883 to ok. 135 lat). %%

## Partycje doskonałe

**Partycja doskonała** liczby $n$ to taka, której składniki sumują się do liczb $1, 2, \ldots, n$ na dokładnie jeden sposób.
Przykłady dla $n = 7$ to $41_3$, $421$, $2_31$, $1_7$.
Riordan^[ [[riordan1978|Riordan (1978)]], s. 124 ] pokazuje, że są w bijekcji z uporządkowanymi rozkładami $n+1$ na czynniki: $4 \cdot 2$, $2 \cdot 2 \cdot 2$, $2 \cdot 4$, $8$.

%% TODO: diagramy Ferrersa (Riordan, s. 114); Charalambides, rozdziały 10 i 11; wzór Faà di Bruno; liczby pięciokątne (Aigner, s. 128) i potrójny iloczyn Jacobiego (Aigner). %%

## Partycje płaszczyzny

W przygotowaniu.

%% Notatki z LaTeXa pod tą sekcją (wyglądają na plan o wielomianach grafów, nie tylko o partycjach płaszczyzny):
Aigner s. 393 i kolejne:
- counting polynomials
- Tutte polynomial of graphs
- restriction/contraction
- At first sight, the polynomial depends on the order in which we delete the edges. It was Tutte's great discovery that in fact, it does not; we always get the same polynomial! This phenomenon will be a recurrent theme for the other polynomials we are going to study.
- niezmiennik Tuttego-Grothendiecka
- the flow polynomial
BEST theorem: The following wonderful result generalizes this to arbitrary directed Eulerian graphs. It is called the BEST theorem after its authors de Bruijn, van Ardenne-Ehrenfest, Smith, and Tutte.
Graf K3,3 nie jest planarny: Aigner, ćwiczenie na s. 465.
Ising problem, Onsager.
Aigner, s. 491 => https://oeis.org/A005130 => atomy tlenu i wodoru. %%

## Literatura

- [[wilf1994|Wilf (1994)]], s. 100–102

%% TODO (źródła): brakuje notatek w zrodla/ i wpisów w bibliografia.bib dla kluczy riordan1978, glaisher1883, alder1979, wilf1994 (opisy w przypisach mają na razie postać „Autor (rok)”). %%
%% TODO (osoby): brakuje notatek w osoby/ dla leonhard-euler, james-glaisher, henry-alder (linki są na razie czerwone). %%

[^lovasz18]: [[lovasz1993|Lovász, Combinatorial Problems and Exercises]], s. 18
