# Sztuka zliczania

**Sztuka zliczania** to wstęp do kombinatoryki, dziedziny matematyki, która zajmuje się głównie liczeniem: badaniem własności skończonych struktur.
Kombinatoryka jest przy tym splątana z innymi gałęziami matematyki i znajduje zastosowania od logiki i fizyki statystycznej po biologię ewolucyjną i informatykę.

%% W LaTeXu wstęp rozdziału był napisany w piracko-żeglarskim tonie („jak stary żeglarski węzeł”, „czarnoksięskie machiny zwane komputerami”, „Arrr!”); tu streszczony zwykłą prozą. %%

## Reguły dodawania i mnożenia

- [[regula-dodawania|Reguła dodawania]]
- [[regula-mnozenia|Reguła mnożenia]]
- [[regula-bijekcji|Reguła bijekcji]]

## Schematy kombinatoryczne

Trzy podstawowe schematy kombinatoryczne to permutacje, kombinacje oraz wariacje.

- [[permutacje|Permutacje]]
- [[kombinacje|Kombinacje]]
- [[wariacje|Wariacje]]

Szczególne rodziny permutacji opisują osobne notatki:

- [[nieporzadki|Nieporządki]], czyli permutacje bez punktów stałych
- [[inwolucje|Inwolucje]]
- [[permutacje-rosnaco-malejace|Permutacje rosnąco-malejące]]
- [[permutacje-z-ograniczeniami|Permutacje z ograniczeniami pozycji]], a wśród nich problem ménage, oraz zliczające je [[wiezomiany|wieżomiany]] i ich zastosowanie do [[dopasowywanie-kart|dopasowywania kart]]

## Zliczanie funkcji

- [[zliczanie-funkcji|Zliczanie funkcji]], a w nim zadania o kulach i pudełkach

## Najdawniejsze dzieje

Zadania kombinatoryczne pojawiają się już w starożytności^[ [Combinatorics](https://en.wikipedia.org/wiki/Combinatorics#History) i [History of combinatorics](https://en.wikipedia.org/wiki/History_of_combinatorics) w angielskiej Wikipedii. ].

- W Indiach Suśruta policzył, ile jest połączeń sześciu smaków (patrz [[regula-bijekcji#Liczba podzbiorów|liczba podzbiorów]]), a Pingala badał wzorce metryczne, które prowadzą do [[liczby-fibonacciego|liczb Fibonacciego]].
- Według Plutarcha Ksenokrates z Chalcedonu (396–314 p.n.e.) wyznaczył liczbę sylab, jakie można utworzyć w języku greckim. Byłaby to pierwsza znana próba rozwiązania trudnego zadania o permutacjach i kombinacjach, ale podany wynik, $1{,}002 \cdot 10^{12}$, wygląda na zbyt okrągły, żeby był czymś więcej niż zgadywaniem.
- Archimedes (III wiek p.n.e.) w *Ostomachionie* być może zliczał ułożenia pewnej układanki.
- Plutarch wspomina też o sporze Chryzypa z Hipparchem, który doczekał się wyjaśnienia dopiero w 1994 roku (patrz [[liczby-schrodera-hipparcha#Historia|liczby Schrödera–Hipparcha]]).

## W przygotowaniu

- Ścieżki kratowe: Charalambides^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 75–82 ]. Problem głosowania (ang. *ballot problem*): na ile sposobów można liczyć głosy tak, by w każdym kroku kandydat N miał więcej głosów niż kandydat K (Bertrand 1887, rozwiązanie André). Zob. też [[liczby-catalana|liczby Catalana]].
- Wzór Wallisa i silnia: Charalambides^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 107 ].
- Przybliżenie Stirlinga: $n! \sim \sqrt{2\pi n} \, (n/e)^n$.
- Nierówności Bonferroniego: Charalambides^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 152 ] (patrz [[zasada-wlaczen-i-wylaczen|zasada włączeń i wyłączeń]]).
- Problem uczennic Kirkmana (ang. *Kirkman's schoolgirl problem*); jedno z rozwiązań korzysta z przestrzeni rzutowej $PG(3, 2)$.

%% Linki z LaTeXa: https://en.wikipedia.org/wiki/Kirkman%27s_schoolgirl_problem (w LaTeXu z literówką w domenie: wikipedia.ox rg). Punkty „Ścieżki kratowe”, „Wzór Wallisa i silnia” i „Nierówności Bonferroniego” były w LaTeXu \paragraph-ami bez treści, na końcu rozdziału. Permutacje bez punktów stałych (Charalambides s. 169–189, funkcja tworząca s. 199, wielomiany Goulda s. 207), problem ménage, problem Oberwolfach i liczby rencontres są w notatce nieporzadki.md. %%
%% Pliki rozdziału w LaTeXu: regula-dodawania, regula-mnozenia, regula-bijekcji (sekcja „Reguły dodawania i mnożenia”); schemat-permutacje (razem z nieporządkami, inwolucjami i permutacjami rosnąco-malejącymi), schemat-kombinacje, schemat-wariacje (sekcja „Schematy kombinatoryczne”); zliczanie funkcji (sekcja „Zliczanie funkcji”); rozwiązania z solucje.tex są wstawione pod zadaniami. %%
