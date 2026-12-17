# Zliczanie funkcji

Funkcji $X \to Y$, gdzie $|X| = m$ oraz $|Y| = n$, jest $n^m$: wartość każdego z $m$ elementów zbioru $X$ można wybrać na $n$ sposobów (patrz [[regula-mnozenia|reguła mnożenia]]).
Wynik ten podają Charalambides^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 37 ] oraz Lovász^[ [[lovasz1993|Lovász, Combinatorial Problems and Exercises]], s. 15 ].

%% Etykieta w LaTeXu: section_zliczanie_funkcji. W LaTeXu było „Jakichkolwiek jest n^m” (funkcji dowolnych, w odróżnieniu od różnowartościowych, surjekcji i bijekcji). Uzasadnienie dopisane. %%

## Kule i pudełka

Model urnowy, w którym kule rozmieszcza się w pudełkach (ang. *balls into boxes*), zaproponował P. MacMahon; pisze o tym Charalambides we wstępie do rozdziału 9^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 339 ].

Na ile sposobów można umieścić $r$ różowych (rozróżnialnych) kul wewnątrz $n$ różnych niebieskich pudełek?
A jeśli kule nie są rozróżnialne?

Rozwiązanie (od Riordana[^riordan9092]).
Dla rozróżnialnych kul rozmieszczenie jest funkcją ze zbioru kul w zbiór pudełek, więc jest $n^r$ rozmieszczeń.
Dla nierozróżnialnych kul liczy się tylko liczba kul $x_i$ w każdym pudełku, czyli nieujemne rozwiązania równania $x_1 + x_2 + \ldots + x_n = r$; takich rozwiązań jest
$$
{n + r - 1 \choose n - 1} = {n + r - 1 \choose r}
$$
(wybiera się, w których z $n+r-1$ miejsc w ciągu kul i przegródek stoją przegródki; patrz też Chen i Koh^[ [[chenkoh1992|Chen, Koh, Principles and techniques in combinatorics]], s. 46 ]).

Na ile sposobów można umieścić $r$ różowych (rozróżnialnych) kul wewnątrz $n$ różnych niebieskich pudełek tak, by żadne nie było puste?
A jeśli kule nie są rozróżnialne?
(Zakłada się $r \ge n$.)

Rozwiązanie (od Riordana[^riordan9092]).
Dla rozróżnialnych kul jest $n! \cdot {r \brace n}$ rozmieszczeń: kule dzieli się na $n$ niepustych grup, co można zrobić na ${r \brace n}$ sposobów ([[liczby-stirlinga|liczby Stirlinga]] drugiego rodzaju), po czym grupy przydziela się pudełkom na $n!$ sposobów.
Dla nierozróżnialnych kul trzeba policzyć dodatnie rozwiązania równania $x_1 + \ldots + x_n = r$; po podstawieniu $y_i = x_i - 1$ są to nieujemne rozwiązania równania $y_1 + \ldots + y_n = r - n$, których jest ${r-1 \choose n-1}$.

Jeżeli nierozróżnialne są nie tylko kule, ale i pudełka, zliczanie rozmieszczeń sprowadza się do zliczania [[partycje|partycji]].

%% Etykiety w LaTeXu: ewdfvjkdsfmwpecdpsdscsd i ddfvdklmfrjnewdkolifs. Rozwiązania w LaTeXu miały błędne wzory (zamienione role n i r, a w pierwszym zadaniu zły dolny indeks): dla nierozróżnialnych kul stało C(n+r-1, r-1), a poprawnie jest C(n+r-1, n-1) = C(n+r-1, r) (tak jest w luźnej notatce Riordan s. 92 i Chen, Koh s. 46); dla kul rozróżnialnych bez pustych pudełek stało n!·S(n, r), a poprawnie n!·S(r, n) (tak jest w luźnej notatce Riordan s. 91, liczby Stirlinga drugiego rodzaju); dla nierozróżnialnych bez pustych pudełek stało C(n-1, r-1), a poprawnie C(r-1, n-1) (tak jest w luźnej notatce Riordan s. 92). Poprawne wzory sprawdzone zliczaniem dla r ≤ 6, n ≤ 4 (wersje z LaTeXu nie zgadzają się). Uzasadnienia dopisane, a założenie r ≥ n dopisane do drugiego zadania. %%

## W przygotowaniu

- Zliczanie funkcji dowolnych, różnowartościowych, surjekcji i bijekcji: Chen i Koh^[ [[chenkoh1992|Chen, Koh, Principles and techniques in combinatorics]], s. 89 ], Aigner^[ [[aigner2007|Aigner, A course in enumeration]], s. 20 ].
- Zliczanie rozmieszczeń: $r$ różnych kul w $n$ różnych pudełkach (Chen i Koh, s. 40; Riordan, s. 90), $r$ różnych kul w identycznych pudełkach (Riordan, s. 99), $r$ identycznych kul w różnych pudełkach (Chen i Koh, s. 42; Riordan, s. 92) oraz to samo, gdy kule w pudełkach są uporządkowane (Riordan, s. 98).
- Model urnowy Charalambidesa: $n$ różnych kul w $k$ różnych urnach to $k^n$ rozmieszczeń; wymaganie, żeby zajętych było $r$ urn, prowadzi do liczb Stirlinga (s. 340); funkcje tworzące w podrozdziale 9.5 (s. 353–358). William Feller (1968) rozwiązał klasyczny problem zapełnienia (ang. *occupancy problem*) i problem kolekcjonera kuponów zasadą włączeń i wyłączeń.
- Problem kolekcjonera kuponów (ang. *coupon collector's problem*): Charalambides^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 313 (numer strony papierowej) ].

%% Luźne notatki z LaTeXu (sekcja „Zliczanie funkcji”), przeniesione do punktów wyżej: „Model urnowy został zaproponowany przez P. MacMahona (balls into boxes) …”, „Zliczanie funkcji (dowolnych, injekcji, surjekcji, bijekcji). Chen, Koh s. 89. Aigner ps. 20.”, „Zliczanie pudełek: …”. Zadanie z Chena i Koha ze s. 56 (rycerze króla Artura, AIME 1983/7) stało w tych notatkach po angielsku; przeniesione i przetłumaczone w kombinacje.md. Notatki o ścieżkach kratowych, wzorze Wallisa, nierównościach Bonferroniego i permutacjach bez punktów stałych przeniesione do sztuka-zliczania.md i nieporzadki.md. %%

[^riordan9092]: [[riordan1978|Riordan (1978)]], s. 90–92
