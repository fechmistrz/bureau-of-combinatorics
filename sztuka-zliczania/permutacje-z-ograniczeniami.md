# Permutacje z ograniczeniami pozycji

**Permutacje z ograniczeniami pozycji** (ang. *permutations with restricted position*) to permutacje, w których niektórym elementom nie wolno zajmować niektórych pozycji.
Riordan poświęca im rozdział 7 i następny^[ [[riordan1978|Riordan (1978)]], rozdział 7, s. 163 ].
Najprostszym przykładem są [[nieporzadki|nieporządki]], czyli rozwiązania problemu rencontres (fr. *problème des rencontres*): element $i$ nie może stać na pozycji $i$.

## Problem ménage

**Problem ménage** (fr. *problème des ménages*; nazwę nadał mu [[edouard-lucas|Édouard Lucas]]^[ Édouard Lucas, *Théorie des nombres*, Paryż 1891, s. 491–495; za [[riordan1978|Riordan (1978)]], s. 163 i bibliografia rozdziału 7, poz. 11 ]) pyta, na ile sposobów można posadzić $n$ małżeństw przy okrągłym stole tak, by kobiety i mężczyźni siedzieli na przemian i żadna żona nie siedziała obok swojego męża^[ [[riordan1978|Riordan (1978)]], s. 163 ].
Miejsca przy stole są rozróżnialne, więc inaczej niż w zadaniu o [[permutacje#Okrągły stół|okrągłym stole]] rozsadzeń różniących się obrotem nie utożsamia się.

Żony można posadzić na $2 \cdot n!$ sposobów: wybiera się, czy zajmą miejsca parzyste, czy nieparzyste, a potem ich kolejność.
Każdemu mężowi zostają wtedy zakazane dwa miejsca obok jego żony, a liczba sposobów posadzenia mężów nie zależy od tego, jak siedzą żony.
Wyznaczenie tej liczby to **zredukowany problem ménage**.
Po ponumerowaniu mężów od $1$ do $n$ chodzi w nim o liczbę permutacji, w których element $i$ nie stoi na pozycji $i$ ani $i+1$ dla $i = 1, \ldots, n-1$, a element $n$ nie stoi na pozycji $n$ ani $1$ (bo stół jest okrągły).

Dla $n = 3, 4, \ldots, 8$ zredukowany problem ma odpowiednio $1, 2, 13, 80, 579, 4738$ rozwiązań (ciąg [A000179](https://oeis.org/A000179) w OEIS).
Pełna odpowiedź na pytanie Lucasa to $2 \cdot n!$ razy ta liczba, na przykład $12$ dla trzech par i $96$ dla czterech.

## Plansze

Ograniczenia można przedstawić na kwadratowej planszy: kolumny odpowiadają elementom, wiersze pozycjom, a krzyżyk na przecięciu wiersza i kolumny oznacza, że ten element nie może stać na tej pozycji.
Dla permutacji czterech elementów plansze problemu rencontres i zredukowanego problemu ménage wyglądają tak^[ [[riordan1978|Riordan (1978)]], s. 163 ]:

```
    1  2  3  4            1  2  3  4
1   ×                 1   ×        ×
2      ×              2   ×  ×
3         ×           3      ×  ×
4            ×        4         ×  ×
     rencontres             ménage
```

Kwadrat o boku $n$ ma $n^2$ pól, a na każdym krzyżyk jest albo go nie ma, więc dla $n$ elementów jest $2^{n^2}$ problemów; pusta plansza odpowiada permutacjom bez ograniczeń.
Wiele z tych problemów to jednak z punktu widzenia zliczania jeden i ten sam problem, bo liczy się względne, a nie bezwzględne położenie krzyżyków: na przykład wszystkie $n^2$ problemów z jednym krzyżykiem są takie same^[ [[riordan1978|Riordan (1978)]], s. 163–164 ].
Riordan pisze, że dokładna liczba różnych problemów dla dowolnego $n$ nie jest znana i że wiele z nich jest bez znaczenia.
Najciekawsze są jego zdaniem trzy rodzaje plansz:

1. „przekątniowe” albo „schodkowe”, jak w problemach rencontres i ménage;
2. prostokąty;
3. trójkąty.

Problemem tego rodzaju jest też zadanie o [[permutacje#Permutacje o ograniczonym przesunięciu|permutacjach o ograniczonym przesunięciu]]: krzyżyki zajmują w nim całą planszę poza pasem złożonym z głównej przekątnej i dwóch przekątnych po każdej jej stronie.

## Problem wież

Każdy problem permutacji z ograniczeniami pozycji sprowadza się do rozstawiania nieatakujących się wież na polach z krzyżykami^[ [[riordan1978|Riordan (1978)]], s. 165 ].
Liczby takich rozstawień zbiera wieżomian planszy, a on wyznacza wielomian trafień, który zlicza permutacje według liczby elementów stojących na zakazanych pozycjach; patrz notatka o [[wiezomiany|wieżomianach]].

## Prostokąty łacińskie

Z planszami schodkowymi wiążą się prostokąty łacińskie^[ [[riordan1978|Riordan (1978)]], s. 164 ].
**Prostokąt łaciński** to prostokątna tablica, której każdy wiersz jest permutacją tych samych $n$ elementów, a w żadnej kolumnie żaden element się nie powtarza.
Pierwszy badał je Euler w 1782 roku.
Przymiotnik „łaciński” oznacza tylko, że elementami są litery łacińskie; odróżnia to te tablice od prostokątów grecko-łacińskich, również rozważanych przez Eulera, w których każde pole zawiera jedną literę grecką i jedną łacińską.

Prostokąt łaciński o dwóch wierszach i $n$ kolumnach można znormalizować, ustawiając pierwszy wiersz w porządku naturalnym; drugi wiersz jest wtedy [[nieporzadki|nieporządkiem]].
Dwuwierszowych prostokątów łacińskich jest więc
$$
L(2, n) = n! \, d_n,
$$
gdzie $d_n$ oznacza liczbę nieporządków zbioru $n$-elementowego; na przykład $L(2, 4) = 4! \cdot 9 = 216$.

Liczbę trzywierszowych prostokątów łacińskich wiąże z rozwiązaniami problemu ménage bardziej skomplikowana zależność, którą Riordan podaje w następnym rozdziale.
Kolejny przypadek, rodzaj potrójnych schodków (po trzy krzyżyki w każdym wierszu, tak jak w problemie rencontres jest jeden, a w problemie ménage dwa), jest dużo trudniejszy i w zawiły sposób wiąże się z czterowierszowymi prostokątami łacińskimi, o których, jak pisze Riordan, mało wiadomo.

## Plansze prostokątne i trójkątne

Plansze prostokątne pojawiają się, gdy niektóre elementy są jednakowe, na przykład w zadaniach o [[dopasowywanie-kart|dopasowywaniu kart]], takich jak w badaniach postrzegania pozazmysłowego^[ [[riordan1978|Riordan (1978)]], s. 164 ].

Plansze trójkątne wiążą się z **problemem Newcomba**, pochodzącym od Simona Newcomba.
Talię kart o dowolnym składzie wykłada się na jeden stos, dopóki karty idą w porządku rosnącym, przy czym kartę równą poprzedniej liczy się jako wyższą; gdy pojawi się karta niższa od poprzedniej, zaczyna się nowy stos.
Na ile sposobów może powstać $k$ stosów?
Ten problem Riordan także omawia w następnym rozdziale.

Jeżeli wszystkie karty są różne, nowy stos zaczyna się przy każdym spadku, więc ułożeń talii $n$ kart dających $k$ stosów jest tyle, ile permutacji o $k-1$ spadkach, czyli [[liczby-eulera|liczba Eulera]] $\left\langle {n \atop k-1} \right\rangle$ (przez odwrócenie kolejności permutacji o $k-1$ spadkach jest tyle samo, co permutacji o $k-1$ wzniesieniach).

## Dwie przekątne

Ile jest permutacji $p$ zbioru $\{1, \ldots, n\}$, w których $p(i) \ne i$ i $p(i) \ne n+1-i$ dla każdego $i$?
Inaczej: ile składników rozwinięcia wyznacznika stopnia $n$ nie zawiera żadnego wyrazu z obu przekątnych^[ [[riordan1978|Riordan (1978)]], zadanie 9, s. 187 ]?
Planszę tworzą obie przekątne kwadratu.
Wiersze $i$ i $n+1-i$ mają te same zakazane kolumny, $i$ oraz $n+1-i$, więc dla $n = 2m$ plansza składa się z $m$ rozłącznych kwadratów $2 \times 2$ i ma [[wiezomiany|wieżomian]] $(1 + 4x + 2x^2)^m$, a dla $n = 2m+1$ dochodzi środkowe pole i czynnik $1 + x$.
Ten sam wieżomian $(1 + 4x + 2x^2)^m$ ma [[dopasowywanie-kart#Po dwie karty każdego rodzaju|dopasowywanie dwóch talii]] złożonych z $m$ par jednakowych kart.
Stąd liczby $A_n(0)$ takich permutacji spełniają rekurencje
$$
A_{2m}(0) = 2m(2m-1) A_{2m-2}(0) + 8m(m-1) A_{2m-4}(0) + (1-2m) 2^m, \qquad A_{2m+1}(0) = 2m \big[ 2A_{2m-1}(0) + A_{2m}(0) \big].
$$
Oto ich pierwsze wartości:

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $A_n(0)$ | 0 | 0 | 0 | 4 | 16 | 80 | 672 | 4752 | 48768 | 440192 | 5377280 | 59245120 |

Jest to ciąg [A003471](https://oeis.org/A003471) w OEIS.

%% Sprawdzone zliczaniem: liczby rozwiązań zredukowanego problemu ménage dla n ≤ 8 (dla n = 1, 2 jest ich 0); liczba wszystkich rozsadzeń przy 2n rozróżnialnych miejscach równa 2·n! razy liczba rozwiązań problemu zredukowanego dla n = 2, 3, 4 (0, 12, 96); L(2, n) = n!·d_n dla n ≤ 5; problem Newcomba dla różnych kart a liczby Eulera dla n ≤ 7. Wartości liczb ménage, przykład L(2, 4) i związek problemu Newcomba z liczbami Eulera nie pochodzą z sekcji 7.1 Riordana; dopisane. U Riordana „2n!” oznacza 2·n!, nie (2n)!. Riordan pisze D_n („displacement number” z rozdziału 3); tu d_n, jak w nieporzadki.md. W A000179 pierwsze wyrazy to a(0) = 1, a(1) = −1 (konwencja wzoru Toucharda). %%
%% Odsyłacz do Lucasa podany za bibliografią rozdziału 7 u Riordana, nie sprawdzony w oryginale. Pracy Eulera z 1782 roku Riordan w tym miejscu nie cytuje. %%
%% „Różne problemy”: Riordan nie precyzuje, kiedy dwa problemy uważa za takie same. Policzone dla n = 1, 2, 3, 4: klas plansz n × n względem permutacji wierszy i kolumn jest 2, 7, 36, 317, a jeśli dopuścić jeszcze transpozycję, 2, 6, 26, 192; różnych ciągów (r_0, r_1, …, r_n), gdzie r_k to liczba rozstawień k nieatakujących się wież na polach z krzyżykami (czyli różnych wieżomianów), jest 2, 6, 24, 142. %%
%% Nazwa notatki wzorowana na partycje-z-ograniczeniami.md; spotyka się też „permutacje z zabronionymi pozycjami”. %%
%% Zadanie 9 sprawdzone przeglądem permutacji dla n ≤ 9 (także wieżomian planszy dla n ≤ 9) i rachunkiem z wieżomianu dla n ≤ 13; obie rekurencje, a_m(0) = A_(2m)(0)/2^m oraz A_1(t) = t, A_3(t) = 4t + 2t³, A_5(t) = 4(4 + 9t + 8t² + 8t³ + t⁵) i zależności 4(m + 1)A_(2m+1)(t) = A'_(2m+2)(t), A_(2m+1)(t) − 4m(1 − t)A_(2m−1)(t) = (2m + t)A_(2m)(t) z części (b) się zgadzają. Błąd w książce: w części (b) na s. 187 stoi A_7(0) = 528; poprawnie 672 (przegląd wszystkich 7! permutacji; daje to też podana tam rekurencja: 6·(2·16 + 80) = 672). Do sprawdzenia w egzemplarzu, bo odczytane ze skanu. Zadanie 6 (proste schodki o wieżomianie (1 + 2x)^m: A_2 = 2t, A_4 = 8(1 + t + t²), A_6 = 48(5 + 6t + 3t² + t³), trzy postacie rekurencji dla a_m(t) i wskazówka) sprawdzone, ale do notatki nie trafiło. %%
