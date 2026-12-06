# Rachunek różnicowy

**Rachunek różnicowy** opiera się na operatorze różnicy $\Delta$, zdefiniowanym wzorem
$$
\Delta f(x) := f(x+1) - f(x).
$$

Operator różnicy $\Delta$ nie daje ładnego wyniku, kiedy działa się nim na funkcję $f(x) = x^n$, dlatego wymienia się zwykłe potęgi na [[potegi-kroczace|kroczące]], na przykład ubywające $x^{\underline{m}} = x \cdot (x-1) \cdot \ldots \cdot (x - (m-1))$.
Zachodzi wtedy
$$
\Delta(x^{\underline{m}}) = m x^{\underline{m-1}}.
$$

%% Z LaTeXa: \index{liczby!Stirlinga}. Definicje potęg kroczących przeniesione do osobnej strony potegi-kroczace. Poprawiony mianownik w sumie k^{\underline m} (w LaTeXu było n+1, powinno być m+1; sprawdzone numerycznie). Etykieta delta_binomial dotyczyła ostatniej równości w „Przydatnych różnicach”. Komentarz „matematyka konkretna, 7.43” stał nad tymi równościami. %%

## Antyróżnica

Klasyczna pochodna ma operator odwrotny, antypochodną (albo inaczej całkę).
Tutaj też istnieje taki operator, antyróżnica (albo suma).
Zapisuje się to jako
$$
g(x) = \Delta f(x) \Longleftrightarrow \sum g(x) \delta x = f(x) + C,
$$
gdzie $C$ oznacza dowolną funkcję okresową $p(x)$ taką, że $p(x) = p(x+1)$.
Taka notacja jest wygodna, bo można ją przedłużyć do sum oznaczonych: przy takich samych założeniach jak wcześniej
$$
\sum_{k=a}^{b-1} g(k) = \sum_a^b g(x) \delta x = f(x) \Big|_a^b = f(b) - f(a).
$$

Z podstawowych praw rachunku różnicowego wynika na przykład, że
$$
\sum_{k=0}^{n-1} k^{\underline{m}} = \left.\frac{k^{\underline{m+1}}}{m+1}\right|_0^n = \frac{n^{\underline{m+1}}}{m+1}.
$$

## Przydatne różnice

Kilka przydatnych różnic zebrano poniżej:
$$
\begin{aligned}
\Delta(x^{\underline{m}}) &= m x^{\underline{m-1}} \\
\Delta(H_x) &= x^{\underline{-1}} = \frac{1}{x+1} \\
\Delta(c^x) &= (c-1) c^x \\
\Delta\left({x \choose m}\right) &= {x \choose m-1}
\end{aligned}
$$

Ostatnia z tych równości, czyli różnica współczynnika dwumianowego, pojawia się w pracy Grahama, Knutha i Patashnika^[ [[grahamknuthpatashnik2011|Graham, Knuth, Patashnik, Matematyka konkretna]], s. 189 ], a pozostałe wcześniej w tej samej książce; wszystkie są dość proste w dowodzie.

## Potęgi zwykłe

Żeby sumować zwykłe potęgi, trzeba je najpierw wyrazić przez [[potegi-kroczace|potęgi kroczące]].
Na przykład $k^2 = k^{\underline{2}} + k^{\underline{1}}$, a w ogólności do konwersji potrzebne są [[liczby-stirlinga|liczby Stirlinga]].

## Sumowanie przez części

Nie istnieje sensowny wzór na różnicę złożenia dwóch funkcji, podobnie zamiana zmiennych nie jest prosta (poza przesunięciami $x \mapsto c \pm x$), ale jest wzór na sumowanie przez części.
Niech $Ef(x) = f(x+1)$.
Wtedy
$$
\sum u \Delta v = uv - \sum Ev \Delta u.
$$

## Szereg Newtona

Różnicowym odpowiednikiem wzoru Taylora jest szereg Newtona^[ [[grahamknuthpatashnik2011|Graham, Knuth, Patashnik, Matematyka konkretna]], s. 220 ]:
$$
f(a+x) = \frac{f(a)}{0!} x^{\underline{0}} + \frac{\Delta f(a)}{1!} x^{\underline{1}} + \frac{\Delta^2 f(a)}{2!} x^{\underline{2}} + \ldots
$$
