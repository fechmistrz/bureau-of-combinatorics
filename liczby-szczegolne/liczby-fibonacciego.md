# Liczby Fibonacciego

**Liczby Fibonacciego** w Europie po raz pierwszy przedstawił [[leonardo-fibonacci|Leonardo Fibonacci]] w księdze matematycznej *Liber abaci* z 1202 roku; użył ich do policzenia rozmiaru populacji królików.
Definiuje się je (liczby, nie króliki) wzorem rekurencyjnym $F_n = F_{n-1} + F_{n-2}$ dla $n \ge 2$, $F_1 = 1$, $F_0 = 0$.

W Indiach znano je dużo wcześniej: do prac Pingali (około 200 roku p.n.e.) sięga zliczanie wzorców sanskryckiej metryki^[ [Fibonacci sequence](https://en.wikipedia.org/wiki/Fibonacci_sequence) w angielskiej Wikipedii. ].
Wers składa się z sylab długich, które trwają dwie jednostki czasu, i krótkich, które trwają jedną.
Wzorców o łącznej długości $m$ jest $F_{m+1}$, bo po skreśleniu ostatniej sylaby zostaje wzorzec długości $m - 1$ albo $m - 2$.

## Gdzie się pojawiają

Słów binarnych długości $n$, które nie zawierają dwóch jedynek obok siebie, jest $F_{n+2}$.
Na przykład dla $n = 4$ jest ich $F_6 = 8$: 0000, 0001, 0010, 0100, 0101, 1000, 1001, 1010.
Równoważnie: tyle jest podzbiorów zbioru $\{1, 2, \ldots, n\}$ bez pary kolejnych liczb.
Podzbiory o ustalonej liczbie elementów zlicza notatka o [[kombinacje#Kombinacje bez kolejnych liczb|kombinacjach]], stąd
$$
\sum_{r} {n - r + 1 \choose r} = F_{n+2}.
$$

Bijekcja z wzorcami metrycznymi jest prosta: w wersie długości $n + 1$ sylabę krótką zastępuje się przez $0$, długą przez $10$, i skreśla ostatnie zero.

**Twierdzenie Zeckendorfa** mówi, że każdą liczbę całkowitą dodatnią można na dokładnie jeden sposób zapisać jako sumę różnych liczb Fibonacciego $F_k$, $k \ge 2$, bez dwóch kolejnych wyrazów ciągu.
Na przykład $100 = 89 + 8 + 3$.

%% Sprawdzone zliczaniem: wzorce metryczne (m < 20), słowa binarne (n < 14), suma współczynników dwumianowych (n < 40), twierdzenie Zeckendorfa dla liczb mniejszych od F_17 = 1597. W starych notatkach było tylko, że każda liczba jest sumą różnych liczb Fibonacciego, z dopiskiem „ZECKENDORF”. %%

## Sumy

Dla $n \ge 0$ zachodzi
$$
\sum_{k=1}^n F_k = F_{n+2} - 1, \qquad \sum_{k=1}^n F_k^2 = F_n F_{n+1}.
$$
Pierwsza równość jest też zadaniem w notatce o [[proste-ciagi-i-ich-funkcje-tworzace|prostych ciągach i ich funkcjach tworzących]].
Druga wynika z tego, że $F_k^2 = F_k (F_{k+1} - F_{k-1}) = F_k F_{k+1} - F_{k-1} F_k$, więc suma się teleskopuje.

%% Obie równości sprawdzone dla n < 40; dowód drugiej dopisany. %%

## Tożsamość Cassiniego i uogólnienia

Jednym z pierwszych twierdzeń udowodnionych o nich była **tożsamość Cassiniego**:
$$
F_{n+1}F_{n-1} - F_n^2 = (-1)^n
$$
odkryta przez [[jean-dominique-cassini|Jean-Dominique Cassiniego]] w 1680 roku, chociaż [[johannes-kepler|Johannes Kepler]] wiedział o niej już w 1608 roku^[Miodrag Petković, *Famous Puzzles of Great Mathematicians*, AMS, 2009, ISBN 9780821848142, s. 30–31.].

Wzór ten ma dwa uogólnienia.
Pierwsze znalazł [[eugene-catalan|Eugène Catalan]] w 1879 roku (dla $r = 1$ wraca tożsamość Cassiniego):
$$
F_n^2 - F_{n-r}F_{n+r} = (-1)^{n-r} F_r^2,
$$
a drugie francuski inżynier Philbert d'Ocagne około 1889 roku (dla $m = n-1$ również wraca tożsamość Cassiniego):
$$
F_mF_{n+1} - F_n F_{m+1} = (-1)^n F_{m-n}.
$$

%% https://hsm.stackexchange.com/questions/2974/history-of-the-docagnes-identity-for-fibonacci-numbers. Tożsamości Cassiniego, Catalana, d'Ocagne'a i Bineta sprawdzone numerycznie (dla d'Ocagne'a przy F_{-n} = (-1)^{n+1} F_n). %%

## Wzór Bineta

Mamy wreszcie **wzór Bineta**:
$$
F_n = \frac{\varphi^n - (1-\varphi)^n}{\sqrt{5}}, \qquad \varphi = \frac{1 + \sqrt{5}}{2}.
$$
Pierwszy raz wzór opublikował [[daniel-bernoulli|Daniel Bernoulli]] w 1728 roku, ale potem został zapomniany (wzór, nie Daniel) i odkryty jeszcze raz przez [[jacques-binet|Jacques'a Bineta]] w 1843 roku.
Wzór wynika też z rozkładu funkcji tworzącej ciągu Fibonacciego na ułamki proste, patrz [[rozwiazywanie-rekurencji-funkcjami-tworzacymi|Rozwiązywanie rekurencji funkcjami tworzącymi]].

## Pokrewne ciągi

Ta sama rekurencja z innymi warunkami początkowymi daje [[liczby-lucasa|liczby Lucasa]].

**Ciąg Padovana** określają wzory $p_0 = p_1 = p_2 = 1$ oraz $p_n = p_{n-2} + p_{n-3}$; zaczyna się od $1, 1, 1, 2, 2, 3, 4, 5, 7, 9, 12, 16, 21, \ldots$
**Ciąg Perrina** spełnia tę samą rekurencję, ale zaczyna się od $3, 0, 2$; dalej są $3, 2, 5, 5, 7, 10, 12, 17, 22, \ldots$
Ciąg Perrina ma się do ciągu Padovana tak, jak liczby Lucasa do liczb Fibonacciego.

%% https://en.wikipedia.org/wiki/Padovan_sequence, https://en.wikipedia.org/wiki/Perrin_number %%

## W przygotowaniu

- [Postać macierzowa](https://en.wikipedia.org/wiki/Fibonacci_sequence#Matrix_form).

%% Z LaTeXa (\index): wzór Bineta. %%
%% TODO (osoby): brakuje notatek w osoby/ dla leonardo-fibonacci, jean-dominique-cassini, johannes-kepler, eugene-catalan, daniel-bernoulli, jacques-binet. %%
