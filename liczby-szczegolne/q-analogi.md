# q-analogi

**q-analog** liczby albo tożsamości to jej wersja zależna od parametru $q$, z której w granicy $q \to 1$ wraca wersja wyjściowa.
Zebrane tu definicje i wzory to treść ćwiczeń 25–35 u Charalambidesa^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 404–409 ], który zakłada $0 < q < 1$; tam też trzeba szukać zadań z ich dowodami.
Inne podejście pokazuje Aigner^[ [[aigner2007|Aigner, A course in enumeration]], s. 36–43 ].

## q-liczby i q-silnie

Liczbę rzeczywistą $x$ zastępuje się $q$-liczbą
$$
[x]_q = \frac{1-q^x}{1-q},
$$
na przykład $[k]_q = 1 + q + \ldots + q^{k-1}$ dla naturalnych $k$.
Dalej określa się $q$-silnię oraz $q$-odpowiednik [[potegi-kroczace|potęgi kroczącej]]:
$$
\begin{aligned}
{[k]}_q! &= [1]_q [2]_q \cdots [k]_q, \\
{[x]}_{k,q} &= [x]_q [x-1]_q \cdots [x-k+1]_q.
\end{aligned}
$$

## q-współczynniki dwumianowe

$q$-współczynnikiem dwumianowym nazywa się iloraz
$$
\begin{bmatrix} x \\ k \end{bmatrix}_q = \frac{[x]_{k,q}}{[k]_q!}.
$$
Dla całkowitych $n \ge k \ge 0$ jest to wielomian zmiennej $q$, czyli [[wspolczynniki-dwumianowe#q-analogi|współczynnik Gaussa]].
Zachodzą dwie rekurencje (ćwiczenie 25):
$$
\begin{aligned}
\begin{bmatrix} x \\ k \end{bmatrix}_q &= \begin{bmatrix} x-1 \\ k-1 \end{bmatrix}_q + q^k \begin{bmatrix} x-1 \\ k \end{bmatrix}_q, \\
\begin{bmatrix} x \\ k \end{bmatrix}_q &= \frac{[x]_q}{[k]_q} \begin{bmatrix} x-1 \\ k-1 \end{bmatrix}_q,
\end{aligned}
$$
a także wzory na ujemny argument i na zamianę $q$ na $1/q$:
$$
\begin{aligned}
\begin{bmatrix} -x \\ k \end{bmatrix}_q &= (-1)^k q^{-kx - k(k-1)/2} \begin{bmatrix} x+k-1 \\ k \end{bmatrix}_q, \\
\begin{bmatrix} x \\ k \end{bmatrix}_{1/q} &= q^{-k(x-k)} \begin{bmatrix} x \\ k \end{bmatrix}_q.
\end{aligned}
$$
Symetrie znane ze zwykłych współczynników dwumianowych zachodzą bez zmian (ćwiczenie 26), natomiast sumy zyskują potęgi $q$ (ćwiczenia 27 i 28), na przykład
$$
\sum_{r=k}^n q^{-rk} \begin{bmatrix} r-1 \\ k-1 \end{bmatrix}_q = q^{-nk} \begin{bmatrix} n \\ k \end{bmatrix}_q.
$$
Iloczyny tej postaci zliczają też [[partycje-z-ograniczeniami#Liczba i wielkość składników|partycje o ograniczonej liczbie i wielkości składników]].

## Wzory dwumianowe

Dwumian Newtona i jego wersja z ujemnym wykładnikiem mają następujące odpowiedniki (ćwiczenie 29):
$$
\begin{aligned}
\prod_{i=1}^n (1+xq^{i-1}) &= \sum_{k=0}^n q^{k(k-1)/2} \begin{bmatrix} n \\ k \end{bmatrix}_q x^k, \\
\prod_{i=1}^n \frac{1}{1-xq^{i-1}} &= \sum_{k=0}^\infty \begin{bmatrix} n+k-1 \\ k \end{bmatrix}_q x^k.
\end{aligned}
$$
Trzeci wzór z tego ćwiczenia, na $(q^x)^n$, to rozwinięcie $x^n$ z notatki o [[wspolczynniki-dwumianowe#q-analogi|współczynnikach dwumianowych]] po podstawieniu $q^x$ w miejsce $x$.

## Tożsamość Vandermonde'a i wzór inwersji

Splot Vandermonde'a przyjmuje postać (ćwiczenie 30)
$$
\begin{bmatrix} x+y \\ n \end{bmatrix}_q = \sum_{k=0}^n q^{(n-k)(x-k)} \begin{bmatrix} x \\ k \end{bmatrix}_q \begin{bmatrix} y \\ n-k \end{bmatrix}_q,
$$
a ćwiczenie 31 to relacja ortogonalności
$$
\sum_{r=k}^n (-1)^{n-r} q^{(n-r)(n-r-1)/2} \begin{bmatrix} n \\ r \end{bmatrix}_q \begin{bmatrix} r \\ k \end{bmatrix}_q = \delta_{n,k}.
$$

## q-liczby Stirlinga

$q$-liczby Stirlinga I rodzaju $s(n, k \mid q)$ (ze znakiem) i II rodzaju $S(n, k \mid q)$ to współczynniki rozwinięć (ćwiczenia 32 i 33)
$$
\begin{aligned}
{[t]}_{n,q} &= q^{-n(n-1)/2} \sum_{k=0}^n s(n, k \mid q) \, [t]_q^k, \\
{[t]}_q^n &= \sum_{k=0}^n q^{k(k-1)/2} S(n, k \mid q) \, [t]_{k,q}.
\end{aligned}
$$
Spełniają rekurencje podobne do tych dla zwykłych [[liczby-stirlinga|liczb Stirlinga]]:
$$
\begin{aligned}
s(n+1, k \mid q) &= s(n, k-1 \mid q) - [n]_q \, s(n, k \mid q), \\
S(n+1, k \mid q) &= S(n, k-1 \mid q) + [k]_q \, S(n, k \mid q),
\end{aligned}
$$
przy czym $s(0, 0 \mid q) = S(0, 0 \mid q) = 1$, a pozostałe wartości z $k = 0$ lub $k > n$ są zerami.

Liczba $(-1)^{n-k} s(n, k \mid q)$ jest sumą iloczynów $[i_1]_q [i_2]_q \cdots [i_{n-k}]_q$ po wszystkich $(n-k)$-elementowych podzbiorach $\{i_1, \ldots, i_{n-k}\}$ zbioru $\{1, \ldots, n-1\}$.
Z kolei $S(n, k \mid q)$ to taka sama suma po wszystkich $(n-k)$-elementowych kombinacjach z powtórzeniami zbioru $\{1, \ldots, k\}$, skąd
$$
\sum_{n=k}^\infty S(n, k \mid q) u^n = u^k \prod_{j=1}^k \frac{1}{1-[j]_q u}.
$$
Obie rodziny są względem siebie ortogonalne:
$$
\sum_{r=k}^n s(n, r \mid q) S(r, k \mid q) = \sum_{r=k}^n S(n, r \mid q) s(r, k \mid q) = \delta_{n,k}.
$$

Mają też wzory jawne (ćwiczenie 34):
$$
\begin{aligned}
S(n, k \mid q) &= \frac{1}{(1-q)^{n-k}} \sum_{r=k}^n (-1)^{r-k} {n \choose r} \begin{bmatrix} r \\ k \end{bmatrix}_q, \\
s(n, k \mid q) &= \frac{1}{(1-q)^{n-k}} \sum_{r=k}^n (-1)^{r-k} q^{(n-r)(n-r-1)/2} \begin{bmatrix} n \\ r \end{bmatrix}_q {r \choose k}.
\end{aligned}
$$

## q-liczby Laha

$q$-liczby Laha bez znaku $|L(n, k \mid q)|$ łączą wstępującą $q$-silnię ze zstępującymi (ćwiczenie 35):
$$
[t+n-1]_{n,q} = q^{n(n-1)/2} \sum_{k=0}^n q^{k(k-1)/2} \, |L(n, k \mid q)| \, [t]_{k,q}.
$$
Dla $1 \le k \le n$ wynoszą
$$
|L(n, k \mid q)| = q^{-n(n-1)/2 + k(k-1)/2} \frac{[n]_q!}{[k]_q!} \begin{bmatrix} n-1 \\ k-1 \end{bmatrix}_q,
$$
co przy $q = 1$ daje zwykłe [[liczby-laha|liczby Laha]] $\frac{n!}{k!} {n-1 \choose k-1}$.

%% Sprawdzone dokładnymi rachunkami na ułamkach dla q = 2/7, 3, −5/3 i małych n, k. Błędy w książce: w ćwiczeniu 27 (s. 405) zamiast q^((m−1)k) powinno być q^(−(m−1)k); w ćwiczeniu 32 (s. 407) w rekurencji stoi {n}_q zamiast [n]_q; w ćwiczeniu 35 (s. 409) w równości [−t]_(n, 1/q) = [−1]^n [t+n−1]_(n, q) liczba [−1] powinna być liczona dla 1/q, a nie dla q (wzór na |L| jest poprawny). %%
