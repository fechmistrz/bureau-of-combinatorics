# Nieporządki

**Nieporządkiem** (ang. *derangement*) nazywa się permutację $\sigma$ zbioru $n$-elementowego bez punktów stałych, czyli takich $x$, że $\sigma(x) = x$.

Nieporządki rozpatrywał po raz pierwszy Pierre de Montmort^[ [[demontmort1708|de Montmort (1708)]] ] (który, swoją drogą, jako pierwszy nazwał trójkąt Pascala trójkątem Pascala).
Wzór na liczbę nieporządków znalazł de Montmort niezależnie od Nicholasa Bernoulliego około 1713 roku.

Liczbę nieporządków zbioru $n$-elementowego oznacza się $d_n$ albo ${!n}$ i nazywa czasem *słabnią* albo *podsilnią* (jak zaproponował William Allen Whitworth).
Ciąg zaczyna się od 1 (dla $n = 0$), 0, 1, 2, 9, 44, 265, 1 854, 14 833, 133 496, 1 334 961, …, jak wspomina ciąg [A000166](https://oeis.org/A000166) w OEIS.

%% Indeks w LaTeXu: trójkąt Pascala. W LaTeXu zdanie o wzorze („Wzór na liczbę nieporządków znalazł niezależnie od Nicholasa Bernoulliego około 1713 roku”) nie miało podmiotu; domyślnie de Montmort (zgodnie z zasada-wlaczen-i-wylaczen.md, gdzie jest mowa o 1713 roku). Komentarz z LaTeXa: „(Aigner s. 10)”. Początek ciągu sprawdzony zliczaniem permutacji (n ≤ 8) i rekurencją. %%

## Rekurencja

Niech $d_n$ oznacza liczbę nieporządków zbioru $n$-elementowego.
Wyprowadzić rekurencję
$$
d_n = (n-1)(d_{n-1} + d_{n-2})
$$
dla $n \ge 2$ z warunkami brzegowymi $d_0 = 1$, $d_1 = 0$ i wywnioskować stąd tak jak Euler, że
$$
d_n = n d_{n-1} + (-1)^n.
$$

Zadanie pochodzi od Aignera^[ [[aigner2007|Aigner, A course in enumeration]], s. 30, 31 ].
Wyprowadzenie pierwszej rekurencji: patrz to cytowanie.
Druga wynika z niej bez trudu: dla $e_n = d_n - n d_{n-1}$ mamy $e_n = -d_{n-1} + (n-1) d_{n-2} = -e_{n-1}$, a $e_1 = d_1 - d_0 = -1$, więc $e_n = (-1)^n$.

Ogólniejszą rekurencję $D_n(t) = n D_{n-1}(t) + (t-1)^n$ dla wielomianu $D_n(t)$, który zlicza permutacje według liczby punktów stałych, wyprowadza Riordan za pomocą [[wiezomiany#Przykład: nieporządki|wieżomianów]]; dla $t = 0$ daje ona drugą z powyższych rekurencji.

%% Etykieta w LaTeXu: aigner_1_52. W LaTeXu rekurencja miała postać d_n = (n-1)(d_{n-1} + d_{n-1}) (literówka, powinno być d_{n-2}); sprawdzone, że wersja z d_{n-2} daje 1, 0, 1, 2, 9, 44, …, a wersja z d_{n-1} nie. Rozwiązanie w LaTeXu: „patrz Aigner, s. 30, 31”; wyprowadzenie drugiej rekurencji z pierwszej dopisane. W LaTeXu było „tak jak Euler około 1809 roku”; Euler zmarł w 1783 roku, a jego artykuł „Calcul de la probabilité dans le jeu de rencontre” (E201) ukazał się w Mémoires de l'académie des sciences de Berlin, t. 7, w 1753 roku (według Euler Archive); datę usunięto z tekstu do rozstrzygnięcia. %%

## Wzór z zasady włączeń i wyłączeń

Znaleźć wzór na $d_n = {!n}$ korzystając z [[zasada-wlaczen-i-wylaczen|zasady włączeń i wyłączeń]].

Rozwiązanie (od Grahama, Knutha i Patashnika^[ [[grahamknuthpatashnik2011|Graham, Knuth, Patashnik, Matematyka konkretna]], s. 223–225 ]).
Dla $1 \le k \le n$ niech $S_k$ oznacza zbiór permutacji $\sigma$ takich, że $\sigma(k) = k$.
Część wspólna dowolnych $i$ zbiorów $S_k$ składa się z permutacji o ustalonych $i$ punktach stałych, więc ma $(n-i)!$ elementów.
Takich rodzin $i$ zbiorów jest dokładnie ${n \choose i}$, zatem z zasady włączeń i wyłączeń
$$
\begin{aligned}
\left|\bigcup_{k=1}^n S_k\right| & = \sum_{k_1} |S_{k_1}| - \sum_{k_1 < k_2} |S_{k_1} \cap S_{k_2}| + \ldots + (-1)^{n+1} \left|\bigcap_{k=1}^n S_k\right| \\
& = {n \choose 1} (n-1)! - {n \choose 2} (n-2)! + \ldots + (-1)^{n+1} {n \choose n} 0! \\
& = \sum_{k=1}^n (-1)^{k+1} {n \choose k} (n-k)! \\
& = n! \sum_{k=1}^n \frac{(-1)^{k+1}}{k!}.
\end{aligned}
$$
Nieporządki to wszystkie pozostałe permutacje, więc wszystkich nieporządków jest
$$
d_n = {!n} = n! - \left|\bigcup_{k=1}^n S_k\right| = n! \sum_{k=0}^n \frac{(-1)^k}{k!} = \left\lfloor \frac{n! + 1}{e} \right\rfloor \qquad (n \ge 1).
$$

%% Etykieta w LaTeXu: graknupat_derang_223_225, równanie eqn:derangement. W LaTeXu w trzecim wierszu rachunku było (n-i)! zamiast (n-k)!, zbiory S_k były określone przez f(k) = k (zamiast σ), a „Zatem wszystkich nieporządków jest …” pomijało odjęcie sumy od n!; poprawione i dopisane. Przekrój i zbiorów S_k to permutacje z co najmniej i ustalonymi punktami stałymi, nie „z i punktami stałymi” – poprawione sformułowanie. Wzór d_n = ⌊(n!+1)/e⌋ sprawdzony dla n = 1, …, 13; dla n = 0 daje 0, a d_0 = 1, dlatego „n ≥ 1”. %%

## Funkcja tworząca

Znaleźć wzór na $d_n = {!n}$ korzystając z funkcji tworzących.

Rozwiązanie. Permutacje zbioru $n$-elementowego można podzielić według zbioru ich punktów stałych; reszta każdej takiej permutacji jest nieporządkiem, stąd
$$
n! = \sum_k {n \choose k} d_{n-k}.
$$
Po podzieleniu przez $n!$ rekurencję tę można zapisać w postaci
$$
1 = \sum_{k=0}^n \frac{1}{k!} \cdot \frac{d_{n-k}}{(n-k)!},
$$
co dla wykładniczej funkcji tworzącej $D(z) = \sum_{n \ge 0} d_n \dfrac{z^n}{n!}$ daje
$$
\frac{1}{1-z} = e^z D(z).
$$
Porównując współczynniki przy $z^n$ po obydwu stronach równości $D(z) = e^{-z} / (1-z)$, dostaje się znowu wzór $d_n = n! \sum_{k=0}^n (-1)^k / k!$.

%% Etykieta w LaTeXu: derang_ft. W LaTeXu nie była określona funkcja D(z) (dopisana jako wykładnicza funkcja tworząca) ani uzasadnienie rekurencji n! = Σ C(n,k) !(n-k) (dopisane: podział według zbioru punktów stałych). Rekurencja sprawdzona dla n ≤ 13. %%

## Punkty stałe losowej permutacji

Niech zmienna losowa $X_n$ oznacza liczbę punktów stałych przypadkowo wybranej permutacji zbioru $[n]$; wybór każdej z nich jest równie prawdopodobny.
Jaka jest wartość oczekiwana zmiennej $X_n$?

Zadanie pochodzi od Aignera^[ [[aigner2007|Aigner, A course in enumeration]], s. 29 ].

Rozwiązanie. Dla $1 \le k \le n$ niech $Y_k$ będzie zmienną losową równą $1$, jeśli $k$ jest punktem stałym wylosowanej permutacji, i $0$ w przeciwnym razie.
Wtedy $X_n = Y_1 + Y_2 + \ldots + Y_n$, a wartość oczekiwana każdej ze zmiennych $Y_k$ to $1/n$.
Z liniowości wartości oczekiwanej (zmienne $Y_k$ nie są niezależne, ale to nie ma tu znaczenia) wartość oczekiwana $X_n$ wynosi $n \cdot \frac{1}{n} = 1$.

%% Etykieta w LaTeXu: aigner_1_38 („SOLUCA NA KOŃCU”). W LaTeXu rozwiązanie mówiło „kombinację liniową niezależnych zmiennych losowych Y_k”; zmienne Y_k nie są niezależne (np. gdy Y_1 = … = Y_{n-1} = 1, to Y_n = 1), a liniowość wartości oczekiwanej nie wymaga niezależności – poprawione. W LaTeXu zmienna w treści zadania nazywała się X, a w rozwiązaniu X_n; ujednolicone. Wartość oczekiwana 1 sprawdzona dokładnie (zliczaniem) dla n ≤ 7. %%

## W przygotowaniu

- Permutacje bez punktów stałych w ujęciu Charalambidesa^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 169–189 ] (osobno s. 191), funkcja tworząca (s. 199) i wielomiany Goulda (s. 207).
- Problem ménage (patrz też [[zasada-wlaczen-i-wylaczen|zasada włączeń i wyłączeń]] i [[permutacje-z-ograniczeniami#Problem ménage|permutacje z ograniczeniami pozycji]]), problem Oberwolfach i liczby rencontres: Riordan^[ [[riordan1978|Riordan (1978)]], s. 57–62 ].

%% Linki z LaTeXa: https://en.wikipedia.org/wiki/M%C3%A9nage_problem, https://en.wikipedia.org/wiki/Oberwolfach_problem, https://en.wikipedia.org/wiki/Rencontres_numbers. W LaTeXu trzy ostatnie hasła stały obok siebie z komentarzem „te trzy obok siebie”. Czerwone zdanie „Permutacje bez punktów stałych – Charalambides, strona 191” z LaTeXa połączone z notatką „permutacje bez punktów stałych: Charalambides, strona 169–189; wft: strona 199; wielomiany Goulda: strona 207”. %%
%% Komentarze Riordana z LaTeXu (parafraza): praktyczne sformułowania problemu – w oryginalnej postaci Montmorta permutację tworzyło losowanie ponumerowanych kul z urny po wymieszaniu, jak w loterii; późniejsza wersja to listy i koperty dobrane losowo, równoważnie porównywanie dwóch talii po n różnych kart; albo rozsypane przez wiatr lub małe dziecko kartki rękopisu, zebrane w pośpiechu. Na s. 60 Riordana: wyznaczenie liczby D_n przez Eulera. %%
