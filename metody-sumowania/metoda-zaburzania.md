# Metoda zaburzania

**Metoda zaburzania** polega na oznaczeniu szukanej sumy przez $S_n$ i przepisaniu $S_{n+1}$ na dwa sposoby: wydzielając pierwszy oraz ostatni składnik.
Jeżeli uda się przekształcić jedną sumę przy pomocy drugiej, to dostaje się równanie, którego rozwiązaniem jest szukana suma.

## Suma ciągu geometrycznego

Można zastosować tę metodę, by znaleźć sumę ciągu geometrycznego.
Ile wynosi poniższa suma?
$$
S_n = \sum_{k=0}^n a x^k
$$

Rozwiązanie. Mamy $S_n + a x^{n+1} = a x^0 + x S_n$, zatem
$$
S_n = \frac{a - a x^{n+1}}{1-x},
$$
jeżeli $x \neq 1$, oraz $S_n = (n+1)a$ w przeciwnym razie.

%% Równanie i wzór sprawdzone numerycznie (200 losowych przypadków). %%
