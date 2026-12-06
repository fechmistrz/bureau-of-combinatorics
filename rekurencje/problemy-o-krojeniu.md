# Problemy o krojeniu

**Problemy o krojeniu** pytają, na ile obszarów co najwyżej można rozciąć płaszczyznę lub przestrzeń zadaną liczbą prostych albo płaszczyzn.

## Krojenie pizzy

Niech $L_n$ oznacza maksymalną liczbę obszarów, na jakie $n$ prostych może rozciąć płaszczyznę.
Mamy $L_0 = 1$ oraz $L_n = L_{n-1} + n$, ponieważ zawsze można dołożyć nową prostą tak, by przecinała każdą poprzednią w jednym punkcie.

Rozwiązaniem tej rekurencji jest
$$
L_n = 1 + \frac{n(n+1)}{2}.
$$

## Krojenie sera

Niech $P_n$ oznacza maksymalną liczbę obszarów, na jakie $n$ płaszczyzn może rozciąć przestrzeń.
Mamy $P_0 = 1$ oraz $P_n = P_{n-1} + L_{n-1}$.

Rozwiązaniem jest
$$
P_n = \sum_{k=0}^3 {n \choose k} = \frac{(n+1)(n^2-n+6)}{6},
$$
gdzie ${n \choose k}$ to [[wspolczynniki-dwumianowe|współczynniki dwumianowe]].

%% https://en.wikipedia.org/wiki/Cake_number (angielska nazwa ciągu P_n to „cake numbers”, a L_n to „lazy caterer's sequence”). Rekurencje i wzory sprawdzone numerycznie dla n < 40 (P_0, …, P_6 = 1, 2, 4, 8, 15, 26, 42), a liczba obszarów n losowych prostych w położeniu ogólnym zliczona geometrycznie dla n ≤ 8. %%
