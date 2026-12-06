# Potęgi kroczące

**Potęgi kroczące** to iloczyny $m$ kolejnych czynników, które różnią się o 1.
Wyróżnia się potęgi *ubywające*
$$
x^{\underline{m}} = x \cdot (x-1) \cdot \ldots \cdot (x - (m-1))
$$
oraz *przyrastające*
$$
x^{\overline{m}} = x \cdot (x+1) \cdot \ldots \cdot (x + (m-1)).
$$
Nazywa się je czasami dolnymi i górnymi silniami, ponieważ $n! = n^{\underline{n}} = 1^{\overline{n}}$.

%% Z LaTeXa: \index{potęga!krocząca}, \index{potęga!ubywająca}. %%

## Rozszerzenie na wykładniki całkowite

Definicja podana wyżej ma sens jedynie dla $m \ge 0$, ale można łatwo ją przedłużyć do wszystkich liczb całkowitych tak, żeby $x^{\underline{m+n}} = x^{\underline{m}} (x-m)^{\underline{n}}$:
$$
x^{\underline{-m}} = \frac{1}{(x+1) \cdot (x+2) \cdot \ldots \cdot (x + m)}.
$$

## Różnica potęgi kroczącej

Operator różnicy $\Delta f(x) = f(x+1) - f(x)$ nie daje ładnego wyniku, kiedy działa się nim na funkcję $f(x) = x^n$, dlatego w [[rachunek-roznicowy|rachunku różnicowym]] zwykłe potęgi zastępuje się kroczącymi.
Dla potęg ubywających zachodzi
$$
\Delta(x^{\underline{m}}) = m x^{\underline{m-1}}.
$$
