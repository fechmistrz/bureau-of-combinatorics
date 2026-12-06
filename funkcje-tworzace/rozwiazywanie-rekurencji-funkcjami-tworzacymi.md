# Rozwiązywanie rekurencji funkcjami tworzącymi

**Rozwiązywanie rekurencji funkcjami tworzącymi** polega na zamianie [[zaleznosc-rekurencyjna|zależności rekurencyjnej]] na równanie dla funkcji tworzącej ciągu: obie strony zależności mnoży się przez $z^n$, sumuje po wszystkich $n$ i korzysta z [[dzialania-na-funkcjach-tworzacych|działań na funkcjach tworzących]].

## Ciąg Fibonacciego

Rozwiązać rekurencję
$$
f_n = f_{n-1} + f_{n-2} + [n = 1],
$$
gdzie przyjmuje się, że $f_n = 0$ dla $n < 0$.

Aigner^[ [[aigner2007|Aigner, A course in enumeration]], s. 93–95 ] używa tego ćwiczenia, żeby pokazać, jak atakować rekurencje funkcjami tworzącymi.

Rozwiązanie. Obie strony mnoży się przez $z^n$ i sumuje po wszystkich $n$:
$$
F(z) = z F(z) + z^2 F(z) + z.
$$
Otrzymane równanie ma dokładnie jedno rozwiązanie,
$$
F(z) = \frac{z}{1-z-z^2}.
$$
Pozostaje rozwinąć tę funkcję w szereg potęgowy i sprawdzić, jaki współczynnik stoi przy $z^n$.
Każdą funkcję wymierną można rozłożyć na ułamki proste: dla $\varphi = \frac{1+\sqrt{5}}{2}$ i $\psi = \frac{1-\sqrt{5}}{2}$ mamy $1 - z - z^2 = (1 - \varphi z)(1 - \psi z)$ oraz $\varphi - \psi = \sqrt{5}$, więc
$$
F(z) = \frac{1}{\sqrt{5}} \left( \frac{1}{1-\varphi z} - \frac{1}{1-\psi z} \right),
$$
a współczynnik przy $z^n$ to
$$
f_n = \frac{1}{\sqrt{5}} \left( \left(\frac{1+\sqrt{5}}{2}\right)^n - \left(\frac{1-\sqrt{5}}{2}\right)^n \right),
$$
czyli znany już [[liczby-fibonacciego|wzór Bineta]].

%% W LaTeXu rozkład na ułamki proste był pominięty („Pominiemy rachunki”); dopisano krótki rachunek (sprawdzony numerycznie razem z samym wzorem Bineta, f_n dla n ≤ 40). Ćwiczenie w LaTeXu miało środowisko exercise z etykietą „ciąg Fibonacciego”; tytuł „ciąg Fibonacciego” zachowano jako nagłówek sekcji. \index{wzór Bineta}. %%

## Rekurencje liniowe o stałych współczynnikach

Aigner^[ [[aigner2007|Aigner, A course in enumeration]], s. 95–96 ] tłumaczy, dlaczego to działa w ogólności.
Jeśli ciąg spełnia rekurencję rzędu $d$,
$$
f(n+d) + c_1 f(n+d - 1) + \ldots + c_d f(n) = 0,
$$
gdzie współczynniki $c_i$ są zespolone i $c_d \neq 0$, to jego funkcja tworząca ma postać
$$
F(z) = \sum_{n=0}^\infty f(n) z^n = \frac{p(z)}{1 + c_1 z + \ldots + c_d z^d},
$$
gdzie wielomian $p$ ma stopień mniejszy niż $d$.
I odwrotnie: każdy szereg takiej postaci spełnia daną rekurencję.
Funkcję $F$ można rozłożyć na ułamki proste, co prowadzi do zwartego wzoru na $f(n)$.

%% Sformułowanie „jest ona równoważna funkcji tworzącej” z LaTeXu rozpisano na dwa kierunki; pierwszy sprawdzony numerycznie (losowa rekurencja rzędu 4), drugi wynika z porównania współczynników przy z^{n+d} w F(z)(1 + c_1 z + … + c_d z^d) = p(z). %%

## Zadania z Aignera

Niech $M_n$ będzie macierzą $n \times n$ złożoną z jedynek pod oraz nad główną przekątną i zer poza nią, czyli $m_{i, j} = [|i-j| = 1]$.
Znaleźć wielomian charakterystyczny $c_n(x) = \det (x I - M_n)$.

Rozwiązanie: Aigner^[ [[aigner2007|Aigner, A course in enumeration]], s. 98 ].

Znaleźć cyfrę stojącą bezpośrednio przed przecinkiem i pierwszą cyfrę po przecinku w rozwinięciu dziesiętnym liczby $(\sqrt{2} + \sqrt{3})^{1980}$.

Rozwiązanie: Aigner^[ [[aigner2007|Aigner, A course in enumeration]], s. 99–100 ].

%% W LaTeXu zadanie o liczbie (√2+√3)^1980 brzmiało „Znaleźć pierwsze cyfry przed i za przecinkiem”; zinterpretowano jako cyfrę przed przecinkiem i pierwszą po przecinku (wartość to t − (5 − 2√6)^990, gdzie t = (5+2√6)^990 + (5−2√6)^990 jest liczbą całkowitą spełniającą t_k = 10 t_{k−1} − t_{k−2}, t_0 = 2, t_1 = 10; odjemnik jest dodatni i mniejszy od 10^{-900}, więc ostatnia cyfra części całkowitej to 7, a po przecinku stoi ponad 900 dziewiątek). Dla macierzy M_n sprawdzone numerycznie (n ≤ 8), że c_n(x) = x c_{n−1}(x) − c_{n−2}(x), c_0 = 1, c_1 = x. Rozwiązania w LaTeXu to same odwołania do Aignera (s. 98 oraz 99–100); ćwiczenia miały środowisko exercise bez etykiet. %%

Zadanie o sumie początkowych wyrazów ciągu Fibonacciego jest w notatce [[proste-ciagi-i-ich-funkcje-tworzace|Proste ciągi i ich funkcje tworzące]].
