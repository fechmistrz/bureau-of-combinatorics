# Liczby Lucasa

**Liczby Lucasa** $L_n$ spełniają tę samą rekurencję, co [[liczby-fibonacciego|liczby Fibonacciego]], ale mają inne warunki początkowe:
$$
L_0 = 2, \qquad L_1 = 1, \qquad L_n = L_{n-1} + L_{n-2}.
$$
Początkowe wyrazy tego ciągu to $2, 1, 3, 4, 7, 11, 18, 29, 47, 76, 123, 199, \ldots$ ([A000032](https://oeis.org/A000032) w OEIS).

## Krzesła przy okrągłym stole

Dla $n \ge 2$ liczba $L_n$ to liczba sposobów, na jakie można wybrać podzbiór (być może pusty) liczb $1, 2, \ldots, n$ umieszczonych na brzegu koła tak, by nie wybrać sąsiadów^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], przykład 2.29 ].
Można myśleć o krzesłach ustawionych wokół okrągłego stołu, z których żadne dwa sąsiednie nie mogą być zajęte.

Dla krzeseł ustawionych w rzędzie odpowiedzią są [[liczby-fibonacciego#Gdzie się pojawiają|liczby Fibonacciego]], skąd dla $n \ge 3$ wynika
$$
L_n = F_{n+1} + F_{n-1}.
$$
Jeśli bowiem krzesło $n$ jest wolne, pozostaje rząd $n - 1$ krzeseł, a jeśli jest zajęte, jego sąsiedzi muszą być wolni i pozostaje rząd $n - 3$ krzeseł.

%% Sprawdzone zliczaniem dla n = 2, …, 13. Wzór L_n = F_{n+1} + F_{n-1} (dopisany) jest prawdziwy dla wszystkich n ≥ 1. Patrz też https://en.wikipedia.org/wiki/Lucas_number oraz https://math.stackexchange.com/questions/1166269/lucas-numbers-and-fibonacci. %%
