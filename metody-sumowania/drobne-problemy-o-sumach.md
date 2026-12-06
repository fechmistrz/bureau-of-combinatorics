# Drobne problemy o sumach

**Drobne problemy o sumach** to niewielkie zadania dotyczące sum, które nie wymagają osobnych haseł.

## Twierdzenie Goldbacha i Eulera

Euler^[ [[euler1737|Euler, Variæ observationes circa series infinitas]] ] opublikował następujące twierdzenie, przypisując je Goldbachowi; jest ono też zadaniem 2.35 u Grahama, Knutha i Patashnika^[ [[grahamknuthpatashnik2011|Graham, Knuth, Patashnik, Matematyka konkretna]], zadanie 2.35 ].

Dany jest zbiór $P = \{a^b : a, b \in \mathbb{N}, a, b > 1\}$ potęg doskonałych.
Wtedy
$$
\sum_{n \in P} \frac{1}{n-1} = 1.
$$

Dowód Goldbacha wykorzystywał rozbieżny szereg harmoniczny, więc współcześnie równość pokazuje się inaczej:

Pokazać, że
$$
\sum_{m=2}^\infty \sum_{n=2}^\infty \frac{1}{m^n} = 1.
$$

%% Twierdzenie sprawdzone numerycznie: suma 1/(n-1) po potęgach doskonałych do 10^12 daje 0,999999 (ogon rzędu 1/sqrt(N)). Podwójna suma: wewnętrzna suma po n ≥ 2 to 1/(m(m-1)) = 1/(m-1) - 1/m, a suma po m teleskopuje się do 1. W LaTeXu treść tego zadania stała w środowisku solution i nie było rozwiązania, a tytuł pracy Eulera („Variae observationes circa series infinitas”) był w komentarzu. %%

## Ruina gracza

Zadanie o ruinie gracza znajduje się u Charalambidesa^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 242 ].

W przygotowaniu.

%% W LaTeXu zadanie „ruina gracza” (exercise) miało tylko odwołanie do Charalambidesa, s. 242, bez treści. Położenie tego zadania w podrozdziale „Drobne problemy o sumach” jest domyślne (w wklejonym fragmencie stało obok twierdzenia Goldbacha). %%
## Proste sumy

Poniższe sumy czekają na opisanie; wszystkie mają przykłady u Charalambidesa:

- suma ciągu arytmetycznego: [[charalambides2002|Charalambides, Enumerative combinatorics]], przykład 1.10;
- suma kwadratów: [[charalambides2002|Charalambides, Enumerative combinatorics]], przykład 1.11 (funkcjami tworzącymi: [[proste-ciagi-i-ich-funkcje-tworzace|Proste ciągi i ich funkcje tworzące]]);
- suma ciągu geometrycznego: [[charalambides2002|Charalambides, Enumerative combinatorics]], przykład 1.13 (patrz też [[metoda-zaburzania|metoda zaburzania]]).

%% Z pliku „Różne drobiazgi” w LaTeXu: te trzy odwołania stały bez treści, razem z algorytmem Gospera i Gospera–Zeilbergera (osobna notatka sumowanie-hipergeometryczne.md). %%
%% TODO (źródła): brakuje notatki w zrodla/ i wpisu w bibliografia.bib dla klucza euler1737. %%
