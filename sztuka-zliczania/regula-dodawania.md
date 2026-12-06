# Reguła dodawania

**Reguła dodawania** mówi, że jeśli zbiór $S$ jest sumą parami rozłącznych zbiorów $S_1, S_2, S_3, \ldots, S_n$, to
$$
|S| = \left|\bigcup_{k=1}^n S_k\right| = \sum_{k=1}^n |S_k|,
$$
gdzie $|S|$ oznacza moc zbioru $S$, czyli liczbę jego elementów.

Od tych oczywistych stwierdzeń, które leżą u podstaw zliczania, zaczynają Aigner^[ [[aigner2007|Aigner, A course in enumeration]], s. 5 ], Charalambides^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 14–17 ] oraz Chen i Koh^[ [[chenkoh1992|Chen, Koh, Principles and techniques in combinatorics]], s. 1, 2 ]; prawie każdy podręcznik kombinatoryczny zaczyna się od tego samego.
Reguła dodawania służy do rozbijania być może trudnego problemu na prostsze przypadki, rozpatrzenia ich osobno i dodania do siebie wyników.

%% Etykieta w LaTeXu: rule_of_sum. Indeks: reguła dodawania. TODO z LaTeXa: „zliczanie na dwa sposoby, intro?” (patrz przykład z kropkami w regula-bijekcji.md). %%

## Przykład

Flota kapitana Badruka składa się z siedmiu pinas, czterech slupów i dwóch galeonów.
Kapitan potrzebuje udać się na jednym z tych statków na bezludną wyspę w poszukiwaniu skrzyni ze skarbem.
Może wybrać środek podróży na $7 + 4 + 2 = 13$ sposobów.

Ten przykład jest naprawdę elementarny, ale pojawia się (w zmienionej postaci) w większości studenckich skryptów do przedmiotu o nazwie „Kombinatoryka” lub podobnej.

## Suma potęg dwójki

Pokazać, że
$$
\begin{aligned}
& \sum_{k=0}^n 2^k = 2^{n+1} - 1, \\
& \sum_{k=1}^n (n-k) \cdot 2^{k-1} = 2^n - n - 1.
\end{aligned}
$$

Rozwiązanie pierwszej równości pochodzi od Aignera^[ [[aigner2007|Aigner, A course in enumeration]], s. 9 ].
Niech $S$ oznacza rodzinę niepustych podzbiorów zbioru $\{1, 2, \ldots, n+1\}$.
Prawa strona równości opisuje $|S|$ wprost: podzbiorów jest $2^{n+1}$ (patrz [[regula-bijekcji|reguła bijekcji]]), a po odjęciu zbioru pustego zostaje $2^{n+1} - 1$.
Po lewej stronie jest suma mocy zbiorów
$$
S_k = \{A \subseteq \{1, 2, 3, \ldots, n+1\} : \max A = k + 1\}, \qquad k = 0, 1, \ldots, n,
$$
które są parami rozłączne, a ich suma to zbiór $S$.
Zbiór $S_k$ składa się ze zbiorów zawierających element $k+1$ i dowolny podzbiór $\{1, \ldots, k\}$, więc $|S_k| = 2^k$.
Reguła dodawania kończy dowód.

W drugiej równości prawa strona to liczba podzbiorów zbioru $\{1, 2, \ldots, n\}$ o co najmniej dwóch elementach (z $2^n$ podzbiorów odjęto zbiór pusty i $n$ zbiorów jednoelementowych).
Taki podzbiór można zaklasyfikować według jego drugiego co do wielkości elementu $k$: największym elementem jest wtedy jedna z $n-k$ liczb większych od $k$, a pozostałe elementy tworzą dowolny podzbiór zbioru $\{1, \ldots, k-1\}$.
Podzbiorów z drugim największym elementem $k$ jest więc $(n-k) \cdot 2^{k-1}$, a reguła dodawania daje tezę.

%% Etykieta w LaTeXu: sum_of_binary_powers. W LaTeXu rozwiązanie (od Aignera, s. 9) dotyczyło tylko pierwszej równości; rozwiązanie drugiej (klasyfikacja według drugiego co do wielkości elementu) dopisane, a wyjaśnienie |S_k| = 2^k rozwinięte. Obie równości sprawdzone numerycznie dla n < 30, klasyfikację podzbiorów dla n ≤ 11. %%
