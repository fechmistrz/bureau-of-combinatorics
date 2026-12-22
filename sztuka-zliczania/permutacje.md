# Permutacje

**Permutacją** zbioru $A = \{a_1, a_2, \ldots, a_n\}$ złożonego z $n$ różnych elementów nazywa się ułożenie wszystkich elementów $A$ w ciąg.
Słowo „permutacja” pochodzi z łaciny i składa się z dwóch części: *per* (przez, wskroś) oraz *mūtō* (zmieniać, modyfikować).

Na przykład jest sześć permutacji zbioru $A = \{a, b, c\}$: $(a, b, c)$, $(a, c, b)$, $(b, a, c)$, $(b, c, a)$, $(c, a, b)$, $(c, b, a)$.
Ogólnie permutacji zbioru $n$-elementowego jest $n!$: pierwszy wyraz ciągu można wybrać na $n$ sposobów, drugi na $n-1$ i tak dalej (patrz [[regula-mnozenia|reguła mnożenia]]).

%% Etykieta w LaTeXu: subsection_permutacje (odwołanie z rozwiązania zadania o ścieżkach w regula-bijekcji.md). Uzasadnienie wzoru n! dopisane. %%

## Permutacje z powtórzeniami

**Permutacją z powtórzeniami** nazywa się ułożenie w ciąg wszystkich elementów wielozbioru $A$ złożonego z $n_1$ kopii $a_1$, $n_2$ kopii $a_2$, \ldots, $n_k$ kopii $a_k$.
Takich permutacji jest
$$
\frac{(n_1 + n_2 + \ldots + n_k)!}{n_1! \cdot n_2! \cdot \ldots \cdot n_k!}.
$$
Na przykład słów binarnych o $m$ jedynkach i $n$ zerach jest ${m+n \choose m}$, co wykorzystuje zadanie o ścieżkach w notatce o [[regula-bijekcji|regule bijekcji]].

%% W LaTeXu wielozbiór był zapisany jako A = {a_1, a_1, \ldots, a_2, \ldots, a_k} (powtórzone a_1 i brak liczności), a w twierdzeniu było „permuacji” (literówka); poprawione. Przykład ze słowami binarnymi dopisany. %%

%% TODO z LaTeXa: „Są jeszcze r-permutacje? Chen, Koh, s. 32.” (prawdopodobnie to samo co wariacje bez powtórzeń, patrz wariacje.md; do sprawdzenia w Chen, Koh, s. 32). %%

## Okrągły stół

Na ile sposobów można posadzić $n$ małżeństw przy okrągłym stole tak, aby każda żona siedziała obok swojego męża?
A tak, by mężczyźni i kobiety siedzieli naprzemiennie?
(Rozsadzenia, które różnią się tylko obrotem stołu, uważa się za takie same.)

Rozwiązanie (od Chena i Koha^[ [[chenkoh1992|Chen, Koh, Principles and techniques in combinatorics]], s. 17 ]).
W pierwszej wersji każde małżeństwo traktuje się jak jeden blok; $n$ bloków można ustawić przy okrągłym stole na $(n-1)!$ sposobów, a w każdym bloku małżonkowie mogą zamienić się miejscami, więc odpowiedź to $(n-1)! \cdot 2^n$ (dla $n \ge 2$).
W drugiej wersji mężczyzn można posadzić na $(n-1)!$ sposobów, a potem kobiety w $n$ wolnych miejscach między nimi na $n!$ sposobów, czyli jest $(n-1)! \cdot n!$ rozsadzeń.

Chen i Koh przy okazji wprowadzają permutacje cykliczne i zauważają, że problem można znacznie utrudnić (patrz [[permutacje-z-ograniczeniami#Problem ménage|problem ménage]]).

%% Etykieta w LaTeXu: edfmkgvdlfmvgdkfmv. W LaTeXu odpowiedzi stały w odwrotnej kolejności: „(n-1)!·n! oraz (n-1)!·2^n” przy pytaniach „żona obok męża” i „naprzemiennie”, a poprawnie jest odwrotnie (sprawdzone zliczaniem dla n = 2, 3, 4: żona obok męża 4, 16, 96; naprzemiennie 2, 12, 144). Wzór (n-1)!·2^n nie jest prawdziwy dla n = 1 (jest 1 rozsadzenie, a wzór daje 2), dlatego „dla n ≥ 2”. Założenie, że obroty stołu nie dają nowych rozsadzeń (odbicia są różne), dopisane do treści zadania; uzasadnienia rozwiązań dopisane. TODO z LaTeXa: dodać francuskie (ménage) i wpis do indeksu. %%

## Permutacje o ograniczonym przesunięciu

Niech $p_n$ oznacza liczbę permutacji $\pi$ zbioru $\{1, 2, \ldots, n\}$ takich, że dla każdego $k$ mamy $|\pi(k) - k| \le 2$.
Znaleźć funkcję tworzącą ciągu $p_n$.

Zadanie pochodzi od Lovásza^[ [[lovasz1993|Lovász, Combinatorial Problems and Exercises]], s. 39 ].
Ciąg $p_n$ to $1, 1, 2, 6, 14, 31, 73, 172, 400, 932, \ldots$ ([A002524](https://oeis.org/A002524) w OEIS), a jego funkcja tworząca ma postać
$$
P(z) = \frac{1-z}{1 - 2z - 2z^3 + z^5}.
$$

Niech teraz $p_n$ oznacza liczbę permutacji $\pi$ zbioru $\{1, 2, \ldots, 2n\}$ takich, że dla każdego $k$ mamy $|\pi(k) - k| < n$.
Pokazać, że
$$
p_n = \sum_{k=0}^n {n \brace k}^2 (k!)^2.
$$

Zadanie pochodzi od Lovásza^[ [[lovasz1993|Lovász, Combinatorial Problems and Exercises]], s. 40 ].
Kolejne wyrazy tego ciągu (od $n = 1$) to $1, 5, 73, 2069, \ldots$; jest to ciąg A048144 w OEIS.

%% Etykiety w LaTeXu: lovasz_page39_problem33 i lovasz_page40_problem36 (oba z komentarzem „SOLUCA NA KOŃCU”). Funkcja tworząca sprawdzona: jej rozwinięcie zgadza się z liczbą permutacji o |π(k) - k| ≤ 2 policzoną zliczaniem dla n ≤ 9, a ciąg jest w OEIS jako A002524 (potwierdzone w OEIS wraz z funkcją tworzącą). Wzór ze Stirlingami sprawdzony zliczaniem dla n ≤ 4 (wyrazy 1, 5, 73, 2069); numeru A048144 z LaTeXa nie udało się potwierdzić w wyszukiwarce OEIS. W drugim zadaniu w LaTeXu nie było rozwiązania, tylko numer ciągu. %%

## Permutacje spójne

Permutację $\sigma \colon [n] \to [n]$ nazywa się **spójną**, jeśli dla każdego $k < n$ zachodzi $\{\sigma(i) : i \le k\} \neq \{i : i \le k\}$.
Oznaczmy liczbę spójnych permutacji przez $c_n$.
Pokazać, że
$$
\sum_{l=1}^m c_l \cdot (m-l)! = m!.
$$

Zadanie pochodzi od Aignera^[ [[aigner2007|Aigner, A course in enumeration]], ćwiczenie 1.44, s. 29 ]; rozwiązanie: patrz to cytowanie.

%% Etykieta w LaTeXu: aigner_1_44. W LaTeXu w tezie było c(l) zamiast c_l; ujednolicone. Rozwiązanie w LaTeXu: „patrz cytowanie”. Teza sprawdzona zliczaniem dla m ≤ 7 (c_1, …, c_7 = 1, 1, 3, 13, 71, 461, 3447). %%

## Problem stu więźniów

Dyrektor więzienia daje stu skazańcom na śmierć, ponumerowanym od 1 do 100, ostatnią szansę.
W pokoju znajduje się szafa ze 100 szufladami.
Dyrektor losowo umieszcza numer każdego więźnia w zamkniętej szufladzie.
Więźniowie wchodzą do pokoju jeden po drugim.
Każdy więzień może otworzyć i zajrzeć do 50 szuflad w dowolnej kolejności, po czym szuflady są ponownie zamykane.
Jeśli podczas tego przeszukiwania każdy więzień znajdzie swój numer w jednej z szuflad, wszyscy więźniowie zostaną ułaskawieni; jeśli choć jeden więzień nie znajdzie swojego numeru, wszyscy umrą.
Przed wejściem pierwszego więźnia do pokoju więźniowie mogą omówić strategię, ale nie mogą się komunikować, gdy pierwszy więzień wejdzie i zacznie przeszukiwać szuflady.

Najlepsza strategia jest następująca.
Każdy więzień najpierw otwiera szufladę oznaczoną swoim własnym numerem.
Jeśli ta szuflada zawiera jego numer, więzień kończy i odnosi sukces.
Jeśli nie, w szufladzie znajduje się numer innego więźnia, więc następnie otwiera szufladę oznaczoną tym numerem.
Powtarza ten krok, aż znajdzie swój własny numer, albo ponosi porażkę, jeśli nie znajdzie go w pierwszych pięćdziesięciu otwartych szufladach.

Przy tej strategii wszyscy więźniowie odnoszą sukces dokładnie wtedy, gdy permutacja zadana przez zawartość szuflad nie ma cyklu dłuższego niż 50.
Niech więc $p_n$ oznacza liczbę permutacji zbioru $n$-elementowego, które w rozkładzie na cykle nie mają cykli dłuższych niż $n/2$.
Pokazać, że
$$
\lim_{n \to \infty} \frac{p_n}{n!} = 1 - \log 2.
$$

Zadanie pochodzi od Aignera^[ [[aigner2007|Aigner, A course in enumeration]], ćwiczenie 1.41, s. 29 ].

Rozwiązanie. Permutacji, które mają cykl długości $l > n/2$, jest $n!/l$ (cykl można wybrać na ${n \choose l} (l-1)!$ sposobów, a resztę zbioru ustawić na $(n-l)!$ sposobów).
Dwóch takich cykli permutacja mieć nie może, więc przypadki dla różnych $l$ są rozłączne i
$$
\frac{p_n}{n!} = 1 - \sum_{l = \lfloor n/2 \rfloor + 1}^{n} \frac{1}{l} \longrightarrow 1 - \log 2.
$$
Dla $n = 100$ prawdopodobieństwo sukcesu wynosi $p_{100}/100! \approx 0{,}3118$.

%% Etykieta w LaTeXu: aigner_1_41 („SOLUCA NA KOŃCU”). W LaTeXu opis strategii był skopiowany z listy numerowanej (zostało „Więzień powtarza kroki 2 i 3”), więc kroki połączone w prozę; zdanie „Przy tej strategii wszyscy więźniowie odnoszą sukces dokładnie wtedy, gdy …” dopisane jako łącznik między opisem a p_n. W LaTeXu rozwiązanie miało tylko zdanie o n!/l; dalszy ciąg (rozłączność przypadków, granica i wartość dla n = 100) dopisany. Sprawdzone: liczba permutacji z cyklem długości l > n/2 równa n!/l dla n ≤ 8, p_n/n! = 1 - suma 1/l, p_100/100! = 0,31182782…, p_2000/2000! = 0,30710…, granica 1 - ln 2 = 0,30685…. %%

## Szczególne rodziny permutacji

- [[nieporzadki|Nieporządki]]: permutacje bez punktów stałych
- [[inwolucje|Inwolucje]]: permutacje równe swoim odwrotnościom
- [[permutacje-rosnaco-malejace|Permutacje rosnąco-malejące]]
- [[permutacje-z-ograniczeniami|Permutacje z ograniczeniami pozycji]]: niektóre elementy nie mogą stać na niektórych pozycjach
