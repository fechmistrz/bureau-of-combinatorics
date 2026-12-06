# Zagadka Revego

**Zagadka Revego** to wariant [[wieze-hanoi|wież Hanoi]] z czterema palikami zamiast trzech.
[[henry-dudeney|Henry Dudeney]] zapytał w listopadzie 1896 roku, ile ruchów jest potrzebnych do przeniesienia dziesięciu krążków, kiedy do dyspozycji są cztery paliki zamiast trzech^[ [[dudeney1869|Dudeney, Sphinx Junior's Latest]] ].
Dwa tygodnie później podał odpowiedź: można to osiągnąć wykonując 49, ale nie mniej ruchów.
Ze względu na brak miejsca nie podał uzasadnienia, dlaczego właśnie tyle.
Zadanie pojawiło się jeszcze raz w lekko zmienionej formie jako zagadka Revego^[ [[dudeney1902|Dudeney, The Canterbury puzzles]] ] i długo czekało na pełne rozwiązanie.

## Algorytm Stewarta–Frame'a

Dalszy opis opiera się głównie na artykule [[andreas-hinz|Andreasa Hinza]] i [[ciril-petr|Cirila Petra]]^[ [[hinzpetr2016|Hinz, Petr, Computational solution of an old Tower of Hanoi problem]] ].

Punktem wyjścia jest algorytm podany niezależnie w 1941 roku przez [[bonnie-stewart|Bonniego Stewarta]] oraz [[james-frame|Jamesa Frame'a]]^[ [[stewartframe1941|Stewart, Frame, Problems and Solutions: Advanced Problems: Solutions: 3918]] ].
Aby przenieść $n$ krążków, należy najpierw przełożyć $k$ najmniejszych na drugi palik, przełożyć pozostałe $n-k$ krążków na końcowy palik, nie korzystając z drugiego, wreszcie przełożyć najmniejsze krążki na końcowy palik (dla dobrze wybranego $1 \le k < n$).
Niech $r_n$ oznacza liczbę ruchów, którą algorytm wykonuje przy najlepszym wyborze $k$. Wtedy
$$
r_n = \min \{2 r_k + 2^{n-k} : k < n\} - 1.
$$

Wzór daje kolejno 1, 3, 5, 9, 13, 17, 25, 33, 41, 49, … ruchów potrzebnych do przełożenia 1, 2, 3, … krążków; dla dziesięciu krążków wychodzi więc 49 ruchów, czyli liczba podana przez Dudeneya.

Nikt jednak nie uzasadnił, dlaczego algorytm daje rozwiązanie optymalne, co zauważył już redaktor magazynu, w którym opublikowano ich prace.
[[jens-bode|Jens Bode]] i Andreas Hinz^[ [[bodehinz1999|Bode, Hinz, Results and open problems on the Tower of Hanoi]] ] sprawdzili komputerowo, że tak jest co najmniej do 17 krążków.
Wyniki rozszerzył [[richard-korf|Richard Korf]]^[ [[korf2004|Korf, Best-First Frontier Search with Delayed Duplicate Detection]] ] i dopiero dziesięć lat po jego pracy [[thierry-bousch|Thierry Bousch]]^[ [[bousch2014|Bousch, La quatrième tour de Hanoï]] ] podał dowód poprawności algorytmu Stewarta–Frame'a dla 4 palików.

## Pięć palików

Dudeney zapytał też, ile ruchów potrzeba do przeniesienia 20 (lub w ambitnej wersji, 35) krążków na 5 palikach.
Odpowiedzi udzielili Hinz i Petr^[ [[hinzpetr2016|Hinz, Petr, Computational solution of an old Tower of Hanoi problem]] ]: 20 krążków wymaga 111 ruchów, natomiast 35 krążków to za dużo dla superkomputera, jakim dysponowali.