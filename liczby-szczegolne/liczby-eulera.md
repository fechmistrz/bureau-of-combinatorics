# Liczby Eulera

**Liczba Eulera** $\left\langle {n \atop k} \right\rangle$ to liczba permutacji $\pi_1\pi_2\dots\pi_n$ zbioru $\{1, 2, \ldots, n\}$, które mają $k$ wzniesień (takich miejsc $j$, że $\pi_j < \pi_{j+1}$).
Leonhard Euler badał je w książce *Institutiones calculi differentialis* z 1755 roku.
Aigner^[ [[aigner2007|Aigner, A course in enumeration]], s. 30 ] poświęca im jedno zadanie.

Mamy
$$
\left\langle {n \atop 0} \right\rangle = 1,
\qquad
\left\langle {n \atop 1} \right\rangle = 2^n - (n+1)
$$
i ogólniej
$$
\left\langle {n \atop k} \right\rangle = \sum_{i=0}^k (-1)^i {n+1 \choose i} (k+1-i)^n.
$$

Liczby Eulera spełniają zależność rekurencyjną
$$
\left\langle {n \atop k} \right\rangle = (k+1) \left\langle {n-1 \atop k} \right\rangle + (n-k) \left\langle {n-1 \atop k-1} \right\rangle
$$
dla całkowitych $n > 0$, z warunkami brzegowymi: $\left\langle {0 \atop k} \right\rangle = [k=0]$, $\left\langle {n \atop k} \right\rangle = 0$ dla $k < 0$.

%% Comtet (1974), s. 51 – sprawdzić konwencję indeksowania. %%

## Tożsamość Worpitzky'ego

Liczby Eulera wiążą zwykłe potęgi ze współczynnikami dwumianowymi, jak orzeka **tożsamość Worpitzky'ego**^[ [[worpitzky1883|Worpitzky (1883)]] ]: dla całkowitych $n \ge 0$ zachodzi
$$
x^n = \sum_k \left\langle {n \atop k} \right\rangle {x+k \choose n}.
$$
Ten sam wzór podał już w 1867 roku Li Shanlan w pracy *Duò jī bǐ lèi*.

%% Wzór Schlömilcha – TODO w LaTeXu: Charalambides, strona 277 (patrz też notatka o liczbach Stirlinga). %%

## Związek z polilogarytmem i liczbami Bernoulliego

Dla całkowitych $n \ge 1$ mamy
$$
\operatorname{Li}_{-n}(z) = \frac{1}{(1-z)^{n+1}} \sum_{k=0}^{n-1} \left\langle {n \atop k} \right\rangle z^{n-k}.
$$
Niech $B_n$ oznacza liczby Bernoulliego. Wtedy dla $n \ge 1$
$$
\sum_{k=0}^{n-1} (-1)^k \left\langle {n \atop k} \right\rangle = (4^{n+1} - 2^{n+1}) \cdot \frac{B_{n+1}}{n+1}.
$$

## Liczby Eulera II rodzaju

Permutacje ciągu $1, 1, 2, 2, \ldots, n, n$ takie, że dla każdego $m$ wszystkie liczby pomiędzy dwoma wystąpieniami $m$ są większe od $m$, nazywamy **permutacjami Stirlinga**; jest ich $(2n-1)!!$.
Liczbę takich permutacji, które mają $k$ wzniesień, oznaczamy
$$
\left\langle \!\! \left\langle {n \atop k} \right\rangle \!\! \right\rangle.
$$
Na przykład dla $n = 3$ mamy piętnaście takich permutacji: jedną bez wzniesień, osiem z jednym wzniesieniem i sześć z dwoma wzniesieniami:
- 332211,
- 221133, 221331, 223311, 233211, 113322, 133221, 331122, 331221,
- 112233, 122133, 112332, 123321, 133122, 122331.

Mamy podobną zależność rekurencyjną: dla całkowitych $n > 0$
$$
\left\langle \!\! \left\langle {n \atop k} \right\rangle \!\! \right\rangle = (2n-k-1) \left\langle \!\! \left\langle {n-1 \atop k-1} \right\rangle \!\! \right\rangle + (k+1) \left\langle \!\! \left\langle {n-1 \atop k} \right\rangle \!\! \right\rangle,
$$
z warunkami brzegowymi: $\left\langle \!\! \left\langle {0 \atop k} \right\rangle \!\! \right\rangle = [k=0]$, $\left\langle \!\! \left\langle {n \atop k} \right\rangle \!\! \right\rangle = 0$ dla $k < 0$.

Skąd nazwa „permutacje Stirlinga”?
Wprowadźmy rodzinę wielomianów
$$
P_n(x) := \sum_{k=0}^n \left\langle \!\! \left\langle {n \atop k} \right\rangle \!\! \right\rangle x^k.
$$
Wtedy dla $n \ge 1$
$$
\sum_{m=0}^{\infty} {n+m \brace m} x^m = \frac{x P_n(x)}{(1-x)^{2n+1}},
$$
gdzie ${n \brace k}$ to [[liczby-stirlinga|liczby Stirlinga]] II rodzaju.
Dowód podali Gessel i Stanley^[ [[gesselstanley1978|Gessel, Stanley (1978)]] ].