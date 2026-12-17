# Diagramy Ferrersa

**Diagram Ferrersa** [[partycje|partycji]] $n = x_1 + x_2 + \ldots + x_k$, gdzie $x_1 \ge x_2 \ge \ldots \ge x_k \ge 1$, to układ równo rozmieszczonych punktów, którego $i$-ty wiersz liczy $x_i$ punktów^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 386 ].
Charalambides numeruje wiersze od dołu, więc najdłuższy wiersz leży na dole.

## Partycje sprzężone

**Partycję sprzężoną** dostaje się, czytając ten sam diagram kolumnami: jej $j$-ty składnik to liczba punktów w $j$-tej kolumnie.
Partycja **samosprzężona** to taka, która jest równa swojej sprzężonej.
Poniżej po lewej diagram partycji $532$, po prawej partycji do niej sprzężonej, $3^221^2$:

```
                    •
                    •
• •                 • •
• • •               • • •
• • • • •           • • •
```

Większy przykład, partycja $653^221$ liczby 20 i sprzężona z nią $6542^21$, jest u Charalambidesa^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], rysunek 10.1 i przykład 10.7, s. 386 ].

## Największy składnik

Partycji $n$ na $k$ składników jest tyle samo, co partycji $n$, których największy składnik jest równy $k$.
Dowód przez sprzężenie: twierdzenie 10.7^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 387 ].

## Partycje samosprzężone

Partycji samosprzężonych liczby $n$ jest tyle, ile partycji $n$ na różne nieparzyste składniki, czyli $q_1(n)$ z notatki o [[partycje-z-ograniczeniami|partycjach z ograniczeniami]].
Dowód: twierdzenie 10.8^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 387 ].

Na przykład samosprzężonej partycji $6^253^22$ liczby 25 odpowiada $25 = 11 + 9 + 5$: tyle punktów mają kolejne „kątowniki” diagramu o wierzchołkach na przekątnej.
Ten i drugi przykład, z rysunkami, są w uwadze 10.4^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 387–389 ].

%% Na s. 387 we wzorze (10.29) stoi z_i = 2(x_i − 1) + 1; powinno być z_i = 2(x_i − i) + 1, zgodnie z przykładami z uwagi 10.4. Sprawdzone numerycznie dla n ≤ 40: twierdzenia 10.7 i 10.8 oraz wszystkie przykłady. %%

%% TODO: diagramy Ferrersa u Riordana, s. 114. %%
