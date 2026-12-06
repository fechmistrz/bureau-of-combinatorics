# Wieże Hanoi

**Wieże Hanoi** to łamigłówka matematyczna złożona z trzech palików i $n$ krążków o różnych średnicach.
Na początku wszystkie krążki są nałożone na pierwszym paliku w kolejności malejących średnic, a zadanie polega na przeniesieniu ich na trzeci palik tak, by nie złamać dwóch zasad:
1. W każdym kroku wolno zdjąć z palika szczytowy krążek i nałożyć go na inny palik.
2. Krążek o większej średnicy nie może być nałożony na krążek o mniejszej średnicy.

Niech $h_n$ oznacza minimalną liczbę kroków potrzebnych do przełożenia całej wieży.
Spełnia ona [[zaleznosc-rekurencyjna|zależność rekurencyjną]] $h_{n+1} = 2h_n + 1$ dla $n \ge 0$ z warunkiem początkowym $h_1 = 1$, ponieważ można najpierw przenieść górne $n-1$ krążków, potem przełożyć najszerszy krążek, a na koniec znowu przenieść $n-1$ krążków.

Łamigłówkę wymyślił w 1883 roku francuski matematyk [[edouard-lucas|Édouard Lucas]].
Do gry dołączona była książeczka z instrukcją, opisująca jej rzekome pochodzenie z Tonkinu.
Zgodnie z przytoczoną tam legendą bramini w świątyni w Benares przenoszą "świętą wieżę Brahmy", złożoną z 64 złotych krążków, według tych samych zasad co w grze, a ukończenie wieży ma doprowadzić do końca świata.
Istnieje wiele wariantów tej legendy, mówiących o pradawnym i mistycznym charakterze łamigłówki[^enwiki].

Wzór $h_n = 2^n - 1$ można odgadnąć i udowodnić [[indukcja-matematyczna|indukcyjnie]].
Można też wprowadzić pomocniczy ciąg $h'_n = h_n + 1$, który spełnia rekurencję $h'_{n+1} = 2h'_n$ z warunkiem $h'_1 = 2$.
Jej rozwiązaniem jest $h'_n = 2^n$.
Dla $n = 64$ w tempie jednego ruchu na sekundę, potrzeba około 585 miliardów lat (42 razy więcej niż szacowany wiek wszechświata), by ukończyć przenosiny.

## Warianty

### Ruchy tylko przez środkowy palik

Jeżeli każdy ruch musi dotyczyć środkowego palika, to potrzeba $3^n - 1$ ruchów^[ [[grahamknuthpatashnik2011|Graham, Knuth, Patashnik, Matematyka konkretna]], s. 33 ].
Patrz też [Tower of Hanoi, sekcja „Adjacent pegs”](https://en.wikipedia.org/wiki/Tower_of_Hanoi#Adjacent_pegs) w angielskiej Wikipedii.

### Ruchy zgodne ze wskazówkami zegara

Więcej kłopotu sprawia wariant, w którym każdy ruch trzeba wykonać zgodnie ze wskazówkami zegara (umawiamy się, że paliki leżą na okręgu).
Wieżę $n$ krążków można wtedy przenieść w co najmniej
$$
\frac{(1+\sqrt{3})^{n+1} - (1-\sqrt{3})^{n+1}}{2 \sqrt{3}} - 1
$$
ruchach^[ [[grahamknuthpatashnik2011|Graham, Knuth, Patashnik, Matematyka konkretna]], s. 34 ].

### Podwójna wieża
W jeszcze innej wersji zagadki mamy podwójną wieżę.
Składa się z $2n$ krążków $n$ różnych rozmiarów, po dwa krążki każdego rozmiaru.
Jeżeli krążki tego samego rozmiaru są nieodróżnialne, wystarczają $2^{n+1} - 2$ ruchy, a jeżeli trzeba odtworzyć ich oryginalne ułożenie, potrzeba $2^{n+2} - 5$ przełożeń.

### Losowe ustawienia krążków

Jeżeli ustawienie początkowe i końcowe zostaną wybrane losowo, to przejście od jednego do drugiego wymaga średnio
$$
\frac{466}{885} \cdot 2^n - \frac 1 3 - \frac 1 {5 \cdot 3^{n-1}} + \frac{204 + 18\sqrt{17}}{1003} \left({\frac {5+{\sqrt {17}}}{18}}\right)^{n} + \frac{204 - 18\sqrt{17}}{1003} \left({\frac {5-{\sqrt {17}}}{18}}\right)^{n}
$$
ruchów.
Wzór znaleźli niezależnie [[tat-hung-chan|Tat-Hung Chan]]^[ [[chan1988|Chan, A statistical analysis of the towers of Hanoi problem]] ] oraz [[andreas-hinz|Andreas Hinz]]^[ [[hinz1989|Hinz, The Tower of Hanoi]] ].

### Więcej palików

Wariant z czterema i więcej palikami omawia osobne hasło: [[zagadka-revego|zagadka Revego]].

## W przygotowaniu

- **Zabronione ruchy, paliki w jednym rzędzie:** Amir Sapir, *The Tower of Hanoi with Forbidden Moves*, „The Computer Journal” 47 (1), 2004, s. 20; zob. też [A024023](https://oeis.org/A024023) w OEIS.
- **Magnetyczne wieże Hanoi:** Uri Levy, *The Magnetic Tower of Hanoi*, „Journal of Recreational Mathematics” 35 (3) (2006), 2010, s. 173; [arXiv:1003.0225](https://arxiv.org/abs/1003.0225) [math.CO].
- **Ruchy cykliczne przeciwnie do wskazówek zegara, trzy paliki:** [A005666](https://oeis.org/A005666) w OEIS.
- **Zadanie z *Concrete Mathematics*:** [rozwiązanie na blogu](https://hasinarefinkhan.blogspot.com/2015/02/concrete-mathematics-exercise-solution.html).

## Literatura

- [[chenkoh1992|Chen, Koh, Principles and techniques in combinatorics]], s. 228–231
- [[grahamknuthpatashnik2011|Graham, Knuth, Patashnik, Matematyka konkretna]], s. XXX-XXX
- [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 238

## Linki zewnętrzne

- [Ciąg A007664](https://oeis.org/A007664) w OEIS

## Przypisy
