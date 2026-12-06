# Liczby Fibonacciego

**Liczby Fibonacciego** po raz pierwszy przedstawił [[leonardo-fibonacci|Leonardo Fibonacci]] w księdze matematycznej *Liber abaci* z 1202 roku; użył ich do policzenia rozmiaru populacji królików.
Definiuje się je (liczby, nie króliki) wzorem rekurencyjnym $F_n = F_{n-1} + F_{n-2}$ dla $n \ge 2$, $F_1 = 1$, $F_0 = 0$.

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

%% Z LaTeXa (\index): wzór Bineta. %%
%% TODO (osoby): brakuje notatek w osoby/ dla leonardo-fibonacci, jean-dominique-cassini, johannes-kepler, eugene-catalan, daniel-bernoulli, jacques-binet. %%
