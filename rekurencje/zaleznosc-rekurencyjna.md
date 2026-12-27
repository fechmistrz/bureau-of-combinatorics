# Równania rekurencyjne

**Równanie rekurencyjne**, czyli **zależność rekurencyjna**, określa wyrazy ciągu przez wcześniejsze wyrazy tego samego ciągu.

Jeśli każdy wyraz zależy tylko od $k$ poprzednich, a $k$ nie zależy od $n$, to $k$ nazywa się **rzędem** równania; do wyznaczenia całego ciągu wystarcza wtedy znajomość $k$ początkowych wyrazów.

- [[liczby-fibonacciego|Liczby Fibonacciego]], $F_n = F_{n-1} + F_{n-2}$, spełniają równanie liniowe rzędu $2$ o stałych współczynnikach.
- Silnia, $n! = n \cdot (n-1)!$, spełnia równanie liniowe rzędu $1$, ale jego współczynnik zależy od $n$.
- [[liczby-catalana|Liczby Catalana]], $c_{n+1} = \sum_{k=0}^n c_k c_{n-k}$, spełniają równanie nieliniowe, w którym występują wszystkie poprzednie wyrazy, więc nie ma ono rzędu.

%% W starych notatkach silnia stała obok liczb Catalana jako przykład rekurencji nieliniowej; poprawione. %%

## W przygotowaniu

- Charalambides poświęca relacjom rekurencyjnym cały rozdział: [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 233–275.
- Chen i Koh, od s. 234: [[chenkoh1992|Chen, Koh, Principles and techniques in combinatorics]].
- Metoda repertuaru (ang. *repertoire method*), opisana u Grahama, Knutha i Patashnika: [[grahamknuthpatashnik2011|Graham, Knuth, Patashnik, Matematyka konkretna]].
- Rozwiązywanie rekurencji za pomocą funkcji tworzących: [[rozwiazywanie-rekurencji-funkcjami-tworzacymi|osobna notatka]]; Chen i Koh, s. 255–258.

## Zobacz też

Rekurencje, które pojawiają się w innych notatkach:

- [[wieze-hanoi|Wieże Hanoi]]
- [[zagadka-revego|Zagadka Revego]]
- [[problem-jozefa-flawiusza|Problem Józefa Flawiusza]]
- [[problemy-o-krojeniu|Problemy o krojeniu]]
- [[metoda-czynnika-sumacyjnego|Metoda czynnika sumacyjnego]]

%% Notatki z LaTeXa pod tą sekcją (rozwiązywanie rekurencji funkcjami tworzącymi; Chen, Koh – 255 do 258). Z Wikipedii: funkcje tworzące wprowadził Abraham de Moivre w 1730 roku, by rozwiązywać ogólną rekurencję liniową; nazwa „funkcja tworząca” pochodzi od Laplace'a, a Euler używał tego narzędzia wcześniej, bez nazwy, do problemów z analizy kombinatorycznej i teorii liczb; był też cytat porównujący funkcję tworzącą do worka, w którym nosi się wiele drobnych obiektów naraz. Linki: https://en.wikipedia.org/wiki/Generating_function, https://en.wikipedia.org/wiki/Recurrence_relation, https://en.wikipedia.org/wiki/Linear_recurrence_with_constant_coefficients. %%
%% Nazwa pliku to zaleznosc-rekurencyjna, bo tak wskazywały dotychczasowe linki (do zaleznosc-rekurencyjna w notatkach o wieżach Hanoi i o czynniku sumacyjnym); tytuł „Równania rekurencyjne” pochodzi z LaTeXu (\section{Równania rekurencyjne}). %%
