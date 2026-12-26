# Liczby Bella

**Liczba Bella** $b_n$ to liczba relacji równoważności na zbiorze $n$-elementowym; nazywa się ją $n$-tą liczbą Bella.
Szkocki matematyk [[eric-bell|Eric Temple Bell]]^[ [[bell1938|Bell (1938)]] ] napisał, że liczby Bella były częstym obiektem badań i były wielokrotnie odkrywane na nowo; cytuje tam między innymi Dobińskiego, który udowodnił w 1877 roku wzór o nich.
Bell nazywał je liczbami wykładniczymi, a współczesną notację $b_n$ oraz samą nazwę nadali Becker i Riordan w 1948 roku na cześć, jak nietrudno się domyślić, Bella.
Jest to kolejny przykład działania prawa eponimii Stiglera: byty nie są nazwane na cześć tego, kto je odkrył.

Na przykład $b_3 = 1 + 3 + 1 = 5$, gdyż zbiór $\{1, 2, 3\}$ można podzielić na singletony ($\{1\}$, $\{2\}$, $\{3\}$), singleton i parę ($\{1\}$, $\{2, 3\}$ lub $\{2\}$, $\{1, 3\}$ lub $\{3\}$, $\{1, 2\}$) albo nie dzielić go wcale ($\{1, 2, 3\}$).
Początkowe wyrazy tego ciągu to $1, 1, 2, 5, 15, 52, 203, 877, 4140, \ldots$

%% Ciąg w OEIS: https://oeis.org/A000110 %%

## Relacje bez sąsiadów

Ile jest relacji równoważności na zbiorze $\{1, 2, \ldots, n\}$ takich, że kolejne liczby naturalne nigdy nie należą do jednej klasy abstrakcji?

%% Etykieta w LaTeXu: fdsfjvdkfgnvdkfsedfv. Odpowiedź sprawdzona zliczaniem dla n ≤ 9. %%

Rozwiązanie. Zadanie pochodzi od Aignera[^aigner23]. Odpowiedzią jest $b_{n-1}$.

## Zależność rekurencyjna

Pokazać, że liczby Bella spełniają zależność rekurencyjną
$$
b_{n+1} = \sum_{k=1}^{n+1} {n \choose k-1} b_{n+1-k}
$$
z warunkiem brzegowym $b_0 = 1$.

%% Etykieta w LaTeXu: stackexchange_1974650 (https://math.stackexchange.com/questions/1974650/proof-of-dobinskis-formula-for-bell-numbers). %%

Rozwiązanie. Zadanie pojawia się u Grahama, Knutha i Patashnika^[ [[grahamknuthpatashnik2011|Graham, Knuth, Patashnik, Matematyka konkretna]], s. 413 ], u Charalambidesa^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 97 ] i u Aignera[^aigner23], zapewne także u wielu innych autorów.
Po lewej stronie zlicza się relacje równoważności na zbiorze $\{1, 2, \ldots, n+1\}$.
Po prawej stronie robi się to samo w następujący sposób: najpierw wybiera się podzbiór $k-1$ elementów, które należą do tej samej klasy abstrakcji co liczba $n+1$, by następnie zliczyć wszystkie relacje równoważności na pozostałych elementach.

## Wykładnicza funkcja tworząca

Udowodnić, że wykładnicza funkcja tworząca liczb Bella to
$$
B(x) = \sum_{n=0}^\infty \frac{b_n}{n!} x^n = \exp(\exp(x) - 1).
$$

%% Etykieta w LaTeXu: fkmdsfvoljgnvijmdfvc. %%

Rozwiązanie. Zadanie pochodzi od Lovásza[^lovasz17].
Z zależności rekurencyjnej wynika
$$
\begin{aligned}
\frac{\mathrm{d}}{\mathrm{d}x} B(x) &= \sum_{n=1}^\infty \frac{b_n x^{n-1}}{(n-1)!} \\
&= \sum_{n=0}^\infty \sum_{k=1}^n \frac{x^{k-1}}{(k-1)!} \frac{b_{n-k} x^{n-k}}{(n-k)!} \\
&= \sum_{k=0}^\infty \frac{x^k}{k!} \sum_{m=0}^\infty \frac{b_m x^m}{m!} \\
&= \exp(x) B(x).
\end{aligned}
$$
Powstaje proste równanie różniczkowe, którego rozwiązaniem jest funkcja $B(x) = C \exp(\exp(x))$.
Z warunku początkowego $B(0) = 1$ otrzymuje się wartość stałej $C = \exp(-1)$.

%% https://math.stackexchange.com/ i http://www-groups.mcs.st-andrews.ac.uk/~pjc/Teaching/MT5821/1/l9.pdf były w LaTeXu jako źródła rozwiązań. %%

## Wzór Dobińskiego

Z tej postaci funkcji tworzącej wynika **wzór Dobińskiego**
$$
b_n = \frac 1e \sum_{r=0}^\infty \frac{r^n}{r!}.
$$

Wzór ten mówi, że momenty rozkładu Poissona o średniej 1 wyrażają się liczbami Bella.
Znalazł go [[gabriel-dobinski|Gabriel Dobiński]]^[ [[dobinski1877|Dobiński (1877)]] ] w 1877 roku.

Rozwiązanie. Zadanie pochodzi od Lovásza[^lovasz17]. Mamy
$$
\exp (\exp x - 1) = \frac{1}{e} \exp(\exp x) = \frac{1}{e} \sum_{k=0}^\infty \frac{e^{kx}}{k!} = \frac{1}{e} \sum_{k=0}^\infty \frac{1}{k!} \sum_{n=0}^\infty \frac{(kx)^n}{n!}.
$$
Współczynnik przy $x^n$ musi wynosić $b_n/n!$, skąd wynika już teza.

## Tasowanie talii

Gardner^[ [[gardner1978|Gardner (1978)]] ] opisuje problem, w którym nieoczekiwanie pojawiają się liczby Bella.
Tasuje się talię $n$ kart przez wielokrotne usuwanie wierzchniej karty i ponowne włożenie jej w dowolne miejsce w talii (być może tam, skąd ją przed chwilą wzięto, czyli na samą górę talii).
Wykonanie $n$ ruchów opisanych wyżej prowadzi do $n^n$ różnych tasowań.
Okazuje się, że liczba tasowań, które przywracają talię do początkowej kolejności kart, wynosi $b_n$ (i że $b_n/n^n$ jest znacznie większe niż $1/n!$).

%% https://en.wikipedia.org/wiki/Bell_number#Permutations. Twierdzenie o tasowaniu sprawdzone zliczaniem dla n ≤ 7. %%

## Relacje o parzystych klasach

Niech $q_n$ (odpowiednio: $r_n$) oznacza liczbę relacji równoważności na zbiorze $n$-elementowym takich, że moc każdej klasy abstrakcji jest parzysta (że klas abstrakcji jest parzyście wiele).
Znaleźć wykładnicze funkcje tworzące tych ciągów.

%% Etykieta w LaTeXu: cosh_exp_exp_cosh. W rozwiązaniu w LaTeXu funkcje były zamienione miejscami względem treści (Q = cosh(exp x - 1), R = exp(cosh x - 1)); poprawione i sprawdzone zliczaniem dla n ≤ 10. %%

Rozwiązanie. Zadanie pochodzi od Lovásza^[ [[lovasz1993|Lovász, Combinatorial Problems and Exercises]], s. 18 ].
Patrz ciągi [A024430](https://oeis.org/A024430) i [A005046](https://oeis.org/A005046) w bazie OEIS; szukane funkcje tworzące to
$$
\begin{aligned}
Q(x) &= \sum_{n=0}^\infty \frac{q_n}{n!}x^n = \exp(\cosh x - 1), \\
R(x) &= \sum_{n=0}^\infty \frac{r_n}{n!}x^n = \cosh(\exp x - 1).
\end{aligned}
$$

## W przygotowaniu

- [Uporządkowane liczby Bella](https://en.wikipedia.org/wiki/Ordered_Bell_number), które zliczają podziały zbioru na bloki ustawione w ciąg.

%% TODO: Charalambides, strona 198. %%
%% TODO (osoby): brakuje notatek w osoby/ dla eric-bell i gabriel-dobinski. %%

[^aigner23]: [[aigner2007|Aigner, A course in enumeration]], s. 23
[^lovasz17]: [[lovasz1993|Lovász, Combinatorial Problems and Exercises]], s. 17
