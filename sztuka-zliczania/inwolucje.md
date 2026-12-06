# Inwolucje

**Inwolucja** to permutacja, która jest równa swojej permutacji odwrotnej, czyli (równoważnie) taka, której kwadrat jest permutacją tożsamościową.
Inwolucja składa się wyłącznie z cykli długości $1$ i $2$.
Słowo „inwolucja” zawdzięcza się Desarguesowi, który pracował nad inwolucjami płaszczyzny rzutowej.

## Rekurencja

Niech $i_n$ oznacza liczbę inwolucji zbioru $\{1, 2, \ldots, n\}$.
Znaleźć rekurencję, jaką spełnia ten ciąg.

Rozwiązanie. To jest ciąg [A000085](https://oeis.org/A000085) w OEIS: $i_0 = i_1 = 1$ oraz
$$
i_n = i_{n-1} + (n-1) \cdot i_{n-2} \qquad (n \ge 2).
$$
(Element $n$ jest albo punktem stałym i wtedy reszta jest dowolną inwolucją, albo tworzy dwuelementowy cykl z jednym z pozostałych $n-1$ elementów.)
Wykładnicza funkcja tworząca ciągu $i_n$ to $\exp(x + x^2/2)$.
Patrz też Riordan^[ [[riordan1978|Riordan (1978)]], s. 85 ] i Aigner^[ [[aigner2007|Aigner, A course in enumeration]], s. 29 ].

%% Etykieta w LaTeXu: dfvdvgderfpewkrmdf. W LaTeXu klucz Riordana był zapisany jako „riordan” (obok „riordan1978” w innych miejscach); ujednolicony do riordan1978. Wyjaśnienie rekurencji w nawiasie dopisane. Rekurencja, wartości dla n ≤ 8 (zliczaniem) i wykładnicza funkcja tworząca exp(x + x^2/2) sprawdzone. %%

## Inwolucje bez punktów stałych

Ile jest inwolucji zbioru $[n]$ bez punktów stałych?
Ogólniej: ile jest permutacji tego zbioru bez cykli dłuższych niż $r$ (inwolucje to przypadek $r = 2$)?

Zadanie pochodzi od Aignera^[ [[aigner2007|Aigner, A course in enumeration]], s. 29 ].

Rozwiązanie. To jest ciąg [A001147](https://oeis.org/A001147) w OEIS: takich inwolucji jest zero, jeśli $n$ jest nieparzyste, i $(n-1)!! = (n-1)(n-3) \cdot \ldots \cdot 3 \cdot 1$ w przeciwnym razie (inwolucja bez punktów stałych dzieli zbiór na pary).

Niech $i_n^{(r)}$ oznacza liczbę permutacji zbioru $[n]$ bez cykli dłuższych niż $r$ (więc $i_n^{(2)} = i_n$).
Cykl zawierający element $n+1$ ma długość $j \le r$ i można go wybrać na $n^{\underline{j-1}}$ sposobów, a pozostałe $n + 1 - j$ elementów tworzy dowolną permutację bez cykli dłuższych niż $r$.
Stąd
$$
i_{n+1}^{(r)} = \sum_{k=n-r+1}^n n^{\underline{n-k}} \, i_k^{(r)},
$$
gdzie sumuje się po $k \ge 0$, a $n^{\underline{m}}$ oznacza [[potegi-kroczace|potęgę ubywającą]].

%% Etykieta w LaTeXu: aigner_1_39_b. W LaTeXu drugie pytanie brzmiało „ile jest inwolucji tego zbioru bez cykli dłuższych niż r”, ale inwolucje mają tylko cykle długości 1 i 2, więc pytanie jest dla r ≥ 2 bezprzedmiotowe; podany wzór liczy permutacje bez cykli dłuższych niż r (sprawdzone zliczaniem dla r = 1, …, 4 i n ≤ 7, dla r = 2 daje rekurencję na inwolucje), dlatego treść zadania poprawiona na „permutacji” (zachowano oznaczenie i_n^{(r)}). Zakres sumowania k ≥ 0 dopisany (dla n < r - 1 dolna granica n-r+1 jest ujemna). Inwolucje bez punktów stałych sprawdzone zliczaniem (n ≤ 8); uzasadnienie wzoru dopisane. %%
%% TODO (źródła): brakuje notatki w zrodla/ i wpisu w bibliografia.bib dla klucza riordan1978. %%
