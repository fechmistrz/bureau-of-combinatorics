# Metoda czynnika sumacyjnego

**Metoda czynnika sumacyjnego** pozwala uprościć [[zaleznosc-rekurencyjna|rekurencję]] postaci
$$
a_n T_n = b_n T_{n-1} + c_n
$$
do sumy, przez przemnożenie obu stron przez czynnik sumacyjny $s_n$:
$$
s_n a_n T_n = s_n b_n T_{n-1} + s_n c_n
$$
dobrany tak, by spełniona była równość $s_n b_n = s_{n-1} a_{n-1}$.

## Wyprowadzenie

Kładąc $S_n = s_n a_n T_n$, dostaje się
$$
S_n = S_{n-1} + s_n c_n,
$$
zatem
$$
S_n = s_1 b_1 T_0 + \sum_{k=1}^n s_k c_k,
$$
więc
$$
T_n = \frac{1}{s_n a_n} \left(s_1 b_1 T_0 + \sum_{k=1}^n s_k c_k\right).
$$

## Wybór czynnika sumacyjnego

Jak dobrać $s_n$? Wystarczy wziąć dowolną krotność
$$
s_n = \frac{a_{n-1} a_{n-2} \cdot \ldots \cdot a_1}{b_n b_{n-1} \cdot \ldots \cdot b_2}.
$$

%% W LaTeXu we wzorze na T_n był zabłąkany przecinek przed nawiasem zamykającym (c_k,\right)); usunięty. Warunek na s_n, równanie S_n = S_{n-1} + s_n c_n oraz wzór na T_n sprawdzone numerycznie (100 losowych rekurencji); dla n = 1 suma początkowa S_0 = s_1 b_1 T_0 wynika z warunku na s_n. %%
