# Zasada włączeń i wyłączeń

**Zasada włączeń i wyłączeń** to technika zliczania, która uogólnia znaną metodę obliczania liczby elementów sumy dwóch zbiorów skończonych:
$$
|A \cup B| = |A| + |B| - |A \cap B|,
$$
gdzie $A$ i $B$ są zbiorami skończonymi, a $|S|$ oznacza liczbę elementów zbioru $S$.
Suma rozmiarów obu zbiorów może być zbyt duża, bo niektóre elementy są liczone dwa razy; są to elementy części wspólnej obu zbiorów, więc poprawka polega na odjęciu jej rozmiaru.

Trudno ustalić, kto odkrył zasadę włączeń i wyłączeń. Wiadomo, że Montmort policzył w 1713 roku [[nieporzadki|nieporządki]] zbioru $n$-elementowego („le problème des rencontres”), korzystając właśnie z niej.
W postaci probabilistycznej (gdzie zamiast zbiorów $X$ mamy prawdopodobieństwa $p(X)$) bywa nazywana twierdzeniem Poincarégo.

Zasadzie włączeń i wyłączeń poświęcony jest cały rozdział 3 u Riordana^[ [[riordan1978|Riordan (1978)]], rozdział 3 ].
Zob. też Charalambides^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], od s. 131 ]; ważna jest s. 158 z historią (twierdzenie 4.2: Poincaré, Sylvester, Euler, de Moivre).

## W przygotowaniu

- Nierówności Bonferroniego: Charalambides^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 152 ].
- Problem ménage: Charalambides^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 140 ].

Zastosowanie zasady do permutacji bez punktów stałych opisuje notatka o [[nieporzadki|nieporządkach]].

%% W LaTeXu w tej sekcji był dołączony plik \input{problems/permutations-derangement} (zadania o nieporządkach); jego treść jest teraz w sztuka-zliczania/nieporzadki.md. Nierówności Bonferroniego (Charalambides, s. 152) stały w LaTeXu jako \paragraph w rozdziale o sztuce zliczania. Pierwszy akapit jest polskim sformułowaniem definicji z angielskiej Wikipedii (Inclusion–exclusion principle), która stała w komentarzu LaTeXa. W LaTeXu było „le probleme des rencontres” (bez akcentu) i „s. 131-...” (otwarty zakres stron). %%
%% TODO (źródła): brakuje notatki w zrodla/ i wpisu w bibliografia.bib dla klucza riordan1978 (ten sam klucz jest użyty w notatce o partycjach). %%
