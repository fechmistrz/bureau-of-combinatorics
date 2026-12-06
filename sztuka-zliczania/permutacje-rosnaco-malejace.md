# Permutacje rosnąco-malejące

**Permutacją rosnąco-malejącą** (albo alternującą) zbioru $\{1, 2, \ldots, n\}$ nazywa się taką permutację $\sigma$, że
$$
\sigma(1) < \sigma(2) > \sigma(3) < \sigma(4) > \ldots
$$
Takie permutacje opisują Graham, Knuth i Patashnik^[ [[grahamknuthpatashnik2011|Graham, Knuth, Patashnik, Matematyka konkretna]], s. 418, 631–632 ], którzy używają terminu „rosnąco-malejące”.
Badał je [[desire-andre|Désiré André]] około 1881 roku^[ [[desire1881|André (1881)]] ], dlatego problem ich zliczania nazywa się problemem André.

%% Indeksy w LaTeXu: André, Désiré (osoby); problem André. Zdanie o „pierwszej wersji tego akapitu” (opartej na Grahamie, Knuthu i Patashniku) i o późniejszym odkryciu pracy André przeredagowane. %%

## Liczba permutacji rosnąco-malejących

Ile jest permutacji rosnąco-malejących, czyli permutacji $\sigma$ zbioru $\{1, 2, \ldots, n\}$ takich, że $\sigma(1) < \sigma(2) > \sigma(3) < \sigma(4) > \ldots$?

Rozwiązanie. Niech $a_n$ oznacza szukaną liczbę permutacji.
Ciąg $a_n$ zaczyna się od 1, 1, 1, 2, 5, 16, 61, 272, 1 385, 7 936, 50 521, 353 792, … ([A000111](https://oeis.org/A000111) w OEIS).

Permutacji rosnąco-malejących z największym elementem $n$ na pozycji $2k$ jest
$$
{n-1 \choose 2k-1} a_{2k-1} a_{n-2k}:
$$
elementy stojące na lewo od $n$ (jest ich $2k-1$) wybiera się na ${n-1 \choose 2k-1}$ sposobów i ustawia rosnąco-malejąco, a pozostałe $n-2k$ elementów, które stoją na prawo od $n$, też ustawia się rosnąco-malejąco.
Ponieważ permutacji rosnąco-malejących jest tyle samo, co malejąco-rosnących (wystarczy zamienić $\sigma(i)$ na $n + 1 - \sigma(i)$), to szukanych permutacji z najmniejszym elementem $1$ na pozycji $2k+1$ jest
$$
{n-1 \choose 2k} a_{2k} a_{n-2k-1}.
$$
Dla $n \ge 2$ największy element stoi na pozycji parzystej, a najmniejszy na nieparzystej, więc po zsumowaniu obu wyrażeń po wszystkich możliwościach każda szukana permutacja jest policzona dwa razy; w ogólnym przypadku
$$
2 a_n = \sum_k {n-1 \choose k} a_k a_{n-1-k} + 2[n=0] + [n=1].
$$
Wykładnicza funkcja tworząca $A(z) = \sum_n a_n z^n / n!$ spełnia więc $2A'(z) = A(z)^2 + 1$, a z warunku brzegowego $A(0) = 1$ wynika, że
$$
A(z) = \frac{1 + \sin z}{\cos z} = \tan z + \sec z.
$$

%% Etykieta w LaTeXu: increasing_dekresing. Zamiast oznaczenia a_n w LaTeXu w jednym wzorze stało A_n (2A_n = …), a obok A(z) dla funkcji tworzącej; ujednolicone do a_n. Uzasadnienie dwóch składników sumy i podziału na przypadki dopisane. Sprawdzone: wartości (zliczaniem permutacji dla n ≤ 9), rekurencja 2a_n = … (n ≤ 9), kolejne wyrazy 50521 i 353792 (z tej rekurencji), a także że (1 + sin z) - cos z · A(z) = 0 do z^11. Ciąg A000111 to liczby zygzakowe (Eulera), nie liczby Eulera z notatki liczby-eulera.md (liczby wzniesień permutacji). %%
%% TODO (źródła): brakuje notatki w zrodla/ i wpisu w bibliografia.bib dla klucza desire1881 (opis w przypisie ma na razie postać „André (1881)”). %%
%% TODO (osoby): brakuje notatki w osoby/ dla desire-andre (link jest na razie czerwony). %%
