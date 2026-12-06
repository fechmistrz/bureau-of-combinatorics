# Reguła bijekcji

**Reguła bijekcji** mówi, że jeśli $S$ i $T$ są zbiorami, a $f \colon S \to T$ jest bijekcją, to zbiory $S$ oraz $T$ są równoliczne: $|S| = |T|$.
Regułę opisują Charalambides^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 14 ] oraz Chen i Koh^[ [[chenkoh1992|Chen, Koh, Principles and techniques in combinatorics]], s. 27 ].

Zazwyczaj korzysta się z niej następująco: żeby policzyć elementy zbioru $S$, zamiast robić to wprost szuka się bijekcji $S \to T$ na inny zbiór $T$, którego moc jest znana.
Reguła bijekcji została już użyta w rozwiązaniu zadania o sumie potęg dwójki w notatce o [[regula-dodawania|regule dodawania]].

%% Etykieta w LaTeXu: rule_of_bijection. Indeks: reguła bijekcji. %%

## Liczba podzbiorów

Poniższy przykład pochodzi od Chena i Koha^[ [[chenkoh1992|Chen, Koh, Principles and techniques in combinatorics]], s. 28, 29 ] oraz Charalambidesa^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], przykład 1.7 ].

Niech $X = \{x_1, x_2, \ldots, x_n\}$ będzie skończonym zbiorem $n$-elementowym.
Funkcja, która podzbiorowi $A \subseteq X$ przypisuje ciąg $(a_1, \ldots, a_n)$ taki, że $a_k = [x_k \in A]$, jest bijekcją na zbiór słów binarnych długości $n$ (patrz [[regula-mnozenia|reguła mnożenia]]).
Zatem zbiór $X$ ma $2^n$ podzbiorów.

Zapis $[x_k \in A]$ to **nawias Iversona**: wartość tego wyrażenia wynosi $1$, jeśli zdanie wewnątrz nawiasów jest prawdziwe, i $0$ w przeciwnym razie.
Zbiór wszystkich podzbiorów zbioru $X$ nazywa się **zbiorem potęgowym** i oznacza $\mathfrak P(X)$, więc powyższy przykład można skrócić do „jeśli $|X| = n$, to $|\mathfrak P(X)| = 2^n$”.

Kompendium Suśruty, jeden z najstarszych traktatów poświęconych chirurgii, wspomina, że poprzez mieszanie smaków Ajurwedy (słodkiego, kwaśnego, słonego, ostrego, gorzkiego albo cierpkiego) można uzyskać łącznie $2^6 - 1 = 63$ połączenia.

%% Indeksy w LaTeXu: nawias Iversona, kompendium Suśruty. Link z LaTeXa: https://en.wikipedia.org/wiki/History_of_combinatorics#Earliest_records – według Wikipedii pierwszą wzmiankę o zadaniu kombinatorycznym w Indiach zawierała Bhagavati Sutra (zadanie o tym, ile możliwych … – fragment urwany w LaTeXu). W LaTeXu było „mieszkanie smaków”, poprawione na „mieszanie”. %%

## Suma kolejnych liczb naturalnych

Zliczanie na dwa sposoby pozwala pokazać, że
$$
\sum_{k=1}^n k = \frac 1 2 n (n+1).
$$
W tym celu należy narysować $(n+1) \times (n+1)$ kropek rozmieszczonych na kwadratowej siatce i policzyć, ile ich jest, na dwa sposoby.
Po pierwsze, bezpośredni rachunek pokazuje, że kropek jest $(n+1)^2$.
Po drugie, na głównej przekątnej (w rozumieniu szachowym) leży $n+1$ kropek, pod nią $\sum_{k=1}^n k$ kropek (w kolejnych rzędach od $1$ do $n$) i podobnie nad nią.
Zatem wszystkich kropek jest $\left(2 \sum_{k=1}^n k\right) + (n+1)$ i ostatecznie
$$
\sum_{k=1}^n k = \frac{(n+1)^2 - (n+1)}{2} = \frac 1 2 n (n+1).
$$

%% W LaTeXu przykład kończył się wzorem ((n+1)^2 - (n+1))/2; ostatnia równość dopisana. %%

## Zadania

Na ile sposobów można dostać się z punktu $(0, 0)$ do punktu $(m, n)$, za każdym razem przesuwając się o jeden w górę lub w prawo?

Rozwiązanie (od Chena i Koha^[ [[chenkoh1992|Chen, Koh, Principles and techniques in combinatorics]], s. 27 ]).
Każdą taką drogę można zakodować słowem binarnym o długości $m+n$, w którym jedynki odpowiadają ruchom w prawo, a zera ruchom w górę.
Z notatki o [[permutacje|permutacjach]] (permutacje z powtórzeniami) wiadomo, że takich słów jest ${m+n \choose m}$.

Po rozwiązaniu tego problemu warto zastanowić się nad wariantem, w którym ścieżka nie może przekraczać przekątnej; prowadzi on do [[liczby-catalana|liczb Catalana]].

%% Etykieta w LaTeXu: chenkoh_205670489 (zadanie ze s. 28 u Chena i Koha). Odwołanie z LaTeXa do catalan_dont_cross_diagonal. W LaTeXu było „każdą taką jedynkę możemy zakodować”, poprawione na „drogę”. Sprawdzone zliczaniem dla m, n ≤ 4. %%

Dane są rozłączne zbiory $S_1, S_2, \ldots, S_n$ takie, że $|S_k| = a_k$.
Pokazać, że podzbiorów $X \subseteq \bigcup_{k=1}^n S_k$, których część wspólna z każdym zbiorem $S_k$ ma co najwyżej jeden element ($|X \cap S_k| \le 1$), jest dokładnie $\prod_{k=1}^n (a_k + 1)$.
Wywnioskować stąd, ile dzielników ma liczba całkowita, której rozkład na czynniki pierwsze jest znany.

Zadanie pochodzi od Aignera^[ [[aigner2007|Aigner, A course in enumeration]], ćwiczenie 1.1 ] i Charalambidesa^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], przykład 1.5 ]; rozwiązanie: patrz te cytowania.

%% Etykieta w LaTeXu: aigner_1_1. Rozwiązanie w LaTeXu: „patrz cytowania”. W LaTeXu było „które kroją zbiory S_k co najwyżej jednopunktowo”, przeredagowane. W LaTeXu stał tu też zakomentowany akapit „Rekurencjami będziemy zajmować się bardziej w rozdziale …” (patrz zaleznosc-rekurencyjna.md). %%

Niech $X$ będzie $n$-kątem wypukłym, zaś $f(n)$ liczbą par przekątnych $X$, które przecinają się w jego wnętrzu.
Mamy $f(4) = 1$ i $f(5) = 5$.
Znaleźć rekurencję, którą spełnia $f(n)$, i rozwiązać ją.

Zadanie pochodzi od Aignera^[ [[aigner2007|Aigner, A course in enumeration]], ćwiczenie 1.6 ].
Zamiast rozwiązania podana jest wskazówka do sprawdzenia wyniku: $f(100) = 3\,921\,225$.

Na ile sposobów można uporządkować liczby $1, 2, \ldots, n$ w ciąg tak, że poza pierwszym wyrazem ciągu, każdy następny (nazwijmy go $k$) może się pojawić tylko wtedy, jeśli wśród poprzednich wystąpił już $k-1$ lub $k+1$?

Zadanie pochodzi od Aignera^[ [[aigner2007|Aigner, A course in enumeration]], ćwiczenie 1.7 ].
Zamiast rozwiązania podana jest wskazówka do sprawdzenia wyniku: dla $n = 50$ jest $562\,949\,953\,421\,312$ takich ciągów.

%% Etykiety w LaTeXu: aigner_1_6 i aigner_1_7. Obie wskazówki sprawdzone: liczba par przecinających się przekątnych to C(n,4) dla n ≤ 12 (stąd f(100) = C(100,4) = 3 921 225), a liczba uporządkowań to 2^(n-1) dla n ≤ 8 (stąd 2^49 = 562 949 953 421 312). %%

O permutacji $x_1, x_2, \ldots, x_{2n}$ zbioru $\{1, 2, 3, \ldots, 2n\}$ mówi się, że ma własność $P$, jeśli $|x_k - x_{k+1}| = n$ dla pewnego $k$.
Pokazać, że dla każdego $n$ więcej permutacji ma własność $P$, niż jej nie ma.

Zadanie pochodzi z Międzynarodowej Olimpiady Matematycznej (IMO, 1989, zadanie 6) i występuje u Chena i Koha^[ [[chenkoh1992|Chen, Koh, Principles and techniques in combinatorics]], s. 31 ]; rozwiązanie: patrz to cytowanie.

%% Etykieta w LaTeXu: imo_1989_6. Komentarz z LaTeXa: „Chen, Koh - 41/308” (znaczenie niejasne, może strona w innym wydaniu). W LaTeXu było „własność P” (bez matematyki) i „dla każdego n, więcej permutacji ma własność P niż jej nie ma”. Sprawdzone zliczaniem dla n ≤ 4 (liczby permutacji z własnością P i bez niej: 2 i 0, 16 i 8, 480 i 240, 26 496 i 13 824). %%
