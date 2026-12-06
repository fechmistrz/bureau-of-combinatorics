# Problem Józefa Flawiusza

**Problem Józefa Flawiusza** polega na wskazaniu ostatniej osoby, która przeżyje, gdy $n$ osób stoi w kole i kolejno co $k$-ta z nich jest eliminowana.

Podczas oblężenia Jotapaty w 67 roku n.e. otoczono czterdziestu jeden żydowskich powstańców.
Woleli samobójstwo od pojmania, ale żydowskie prawo religijne zabrania odbierania sobie życia.
Powstańcy ustawili się w kole i kolejno zabijali co trzeciego.
Józef Flawiusz, nie chcąc umierać, szybko policzył, na którym miejscu powinien się ustawić, by być ostatnim.

To sformułowanie problemu pochodzi od [[claude-de-meziriac|Claude'a de Méziriaca]] około 1612 roku.
Historia była wielokrotnie powtarzana po de Méziriacu ze zmieniającymi się liczbami, zarówno powstańców (oryginalnie $n = 41$), jak i tego, co który był eliminowany ($k = 3$).
Na przykład u Hersteina i Kaplansky'ego^[Herstein, I. N.; Kaplansky, I. (1974). *Matters Mathematical*. Harper and Row. ISBN 9780060428037.] mamy $n = 40$ oraz $k = 7$.

%% TODO z LaTeXa: zamienić przypis do Hersteina i Kaplansky'ego na prawdziwe cytowanie (klucz w bibliografia.bib). Dla n = 41 i k = 3 ostatnia ocalała osoba stoi na miejscu 31, a przedostatnia na 16 (sprawdzone symulacją). W LaTeXu było „Jotopaty” (poprawiona pisownia Jotapaty). %%

## Co druga osoba

Najprostszy jest przypadek $k = 2$.
Numeruje się osoby liczbami od $1$ do $n$ i oznacza przez $f_n$ ostatnią osobę, która przeżywa.
Mamy $f_1 = 1$ (oczywiste) oraz
$$
\begin{aligned}
f_{2i} &= 2f_i - 1, \\
f_{2i + 1} &= 2f_i + 1,
\end{aligned}
$$
co pozwala na szybkie znalezienie początkowych wartości ciągu $f_n$, czyli $1, 1, 3, 1, 3, 5, 7, \ldots$.
Są to kolejne liczby nieparzyste mniejsze od $2, 4, 8, 16, \ldots$.
Zapisując $n$ jako $2^m + l$, gdzie $0 \le l < 2^m$ (lub inaczej, $m$ jest maksymalne), dostaje się $f_n = 2l + 1$.

## Co trzecia osoba

Przypadek $k = 3$ jest trudniejszy, ale nadal nie zbyt trudny.
[[lorenz-halbeisen|Halbeisen]] i [[norbert-hungerbuhler|Hungerbühler]]^[ [[halbeisen1997|Halbeisen, Hungerbühler (1997)]] ] pokazali w 1997 roku, że istnieje stała $\alpha \approx 0.8111$ o następującej własności.
Niech $m$ będzie największą liczbą całkowitą taką, że $\alpha \cdot (3/2)^m$ po zaokrągleniu ($M$) nie przekracza $n$.
Wtedy
$$
f_n = 3(n - M) + \frac{3}{2} \pm \frac{1}{2}
$$
dla wszystkich $n \ge 5$, gdzie wybiera się $+$, gdy zaokrąglono w górę, i $-$, gdy w dół.

Andrew M. Odlyzko i Herbert S. Wilf zaproponowali wzór na $j_{n,3}$, czyli $f_n$ dla $k = 3$:
$$
j_{n,3} = 3n+1 - \left\lfloor K_3 \cdot 1.5^{\lceil \log_{1.5} ((2n+1) / K_3)\rceil} \right\rfloor,
$$
gdzie $K_3 \approx 1.622\,270\,503$.

%% Źródła z LaTeXa: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/13435C4851F0CA24F64E08357C9D64F1/S0017089500008272a.pdf/functional_iteration_and_the_josephus_problem.pdf (wzór Odlyzki i Wilfa) oraz https://www.deltami.edu.pl/2020/01/raz-dwa-trzy-wychodzi-ty/ (stała). W LaTeXu stała K_3 miała cyfry 1.622 705 028; poprawna wartość to 1.622 270 503 (wzór zgadza się wtedy z symulacją dla wszystkich n ≤ 4000, ze starą stałą tylko dla 798 z 4000). Stała alfa: wzór Halbeisena i Hungerbühlera sprawdzony dla 5 ≤ n ≤ 6000, wychodzi alfa z przedziału [0.81107, 0.81117], więc 0.8111 jest poprawne. %%

## Programowanie dynamiczne

Przypadek $k \ge 4$ można rozwiązać, korzystając z programowania dynamicznego.
Niech powstańcy mają przypisane liczby $1, 2, 3, \ldots$.
Po zabiciu $k$-tej osoby zostaje krąg $n - 1$ osób i odlicza się od osoby, która stała na miejscu $(k \bmod n) + 1$.
Daje to zależność rekurencyjną:
$$
f_n = \begin{cases}
1 & \text{dla } n = 1, \\
((f_{n-1} + k - 1) \bmod n) + 1 & \text{dla } n > 1.
\end{cases}
$$

Daje się to zapisać prościej, jeśli liczy się od zera:
$$
g_n = \begin{cases}
0 & \text{dla } n = 1, \\
(g_{n-1} + k) \bmod n & \text{dla } n > 1.
\end{cases}
$$

Dla małych $k$ oraz dużych $n$ warto przyjąć inną strategię: zabić równocześnie $k$-tą, $2k$-tą, …, $\lfloor n/k \rfloor k$-tą osobę, po czym zmienić numerowanie.

%% W LaTeXu po tym zdaniu stał niedokończony wzór: g_n = { 0 dla n = 1; (g_{n-1} + k) mod n dla 1 < n < k; ... }. Rekurencje f_n i g_n sprawdzone symulacją (k = 2, …, 9, n ≤ 80); działają dla każdego k, nie tylko k ≥ 4. %%

## Pozycja przyjaciela

Dla każdego początkowego ustawienia (pozycji Flawiusza wśród $n$ osób) można dobrać takie $k$, żeby Flawiusz przeżył.
Jest to treść zadania 1.23 u Grahama, Knutha i Patashnika^[ [[grahamknuthpatashnik2011|Graham, Knuth, Patashnik, Matematyka konkretna]], zadanie 1.23 ].
Wcześniejsze zadanie 1.13 pyta, gdzie powinien ustawić się przyjaciel Flawiusza, żeby też nie zginął.
Odpowiedź brzmi: na pozycji $1$ ($n = 3$), $3$, $5$, $1$ ($n = 6$), $3, 5, 7, 9, 11$, $1$ ($n = 12$) i tak dalej; widać już, że tym razem trzeba przedstawić $n$ w postaci $3 \cdot 2^m + l$, a odpowiedzią jest wtedy $2l + 1$.

%% Odpowiedź 2l + 1 dla n = 3 * 2^m + l dopisana do wzorca z LaTeXu; sprawdzona symulacją (przedostatnia eliminowana osoba przy k = 2) dla n = 3, …, 600. Zadanie 1.23 (istnienie k dla każdej pozycji) sprawdzone dla n ≤ 10. %%

## W przygotowaniu

- Dokładny wzór rekurencyjny dla strategii równoczesnego usuwania $k$-tej, $2k$-tej, …, $\lfloor n/k \rfloor k$-tej osoby.
- Matematyka konkretna, zadanie 1.21 (dobrzy i źli).

%% TODO (źródła): brakuje notatki w zrodla/ i wpisu w bibliografia.bib dla klucza halbeisen1997. %%
%% TODO (osoby): brakuje notatek w osoby/ dla claude-de-meziriac, lorenz-halbeisen, norbert-hungerbuhler. %%
