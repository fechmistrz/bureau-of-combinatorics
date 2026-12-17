# Funkcje tworzące

**Funkcja tworząca** ciągu $a_0, a_1, a_2, \ldots$ to formalny szereg potęgowy $a_0 + a_1 x + a_2 x^2 + \ldots$, którego współczynnikami są wyrazy tego ciągu.
Nie rozpatruje się analitycznych własności takiego szeregu, dlatego
$$
F(x) = \sum_{n=0}^\infty n! \cdot x^n = 1 + x + 2x^2 + 6x^3 + 24x^4 + 120x^5 + \ldots
$$
jest dobrze zdefiniowanym obiektem, nawet jeśli promień zbieżności szeregu wynosi $0$ (funkcja $f \colon \mathbb R \to \mathbb R$, którą ten szereg zadaje, jest wtedy określona tylko w punkcie $x = 0$).

Graham, Knuth i Patashnik^[ [[grahamknuthpatashnik2011|Graham, Knuth, Patashnik, Matematyka konkretna]], s. 369 ] piszą: *„(…) będziemy w tym rozdziale ignorować kwestię zbieżności szeregów. Stanowi ona bardziej przeszkodę niż pomoc”*.
Wilf^[ [[wilf1994|Wilf (1994)]], s. 30 ] wspomina: *„the point of this section is that there's no need for the guilt, because the various manipulations can be carried out in the ring of formal power series, where questions of convergence are nonexistent”*.
Podobne opinie znaleźć można w każdym podręczniku kombinatoryki, na przykład u Aignera^[ [[aigner2007|Aigner, A course in enumeration]], s. 53 ].

Charalambides poświęcił funkcjom tworzącym cały szósty rozdział swojej książki^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 191–231 ].
Pisze tam, że wynalazcą funkcji tworzących był [[pierre-simon-laplace|Laplace]] i że opisywana metoda ma związek z rachunkiem symbolicznym Blissarda (ang. *umbral calculus*), którym nie ma tu potrzeby się zajmować.

%% Z LaTeXa: komentarz „Graham, Knuth, Patashnik 7: Funkcje tworzące” (rozdział 7 Matematyki konkretnej) oraz \index[persons]{Laplace}. W LaTeXu autorzy cytatu byli zapisani jako „Graham, Patashnik, Oren” (Oren to imię Patashnika); poprawiono na „Graham, Knuth, Patashnik”. Pominięto żartobliwe zakończenie „ale nie zaśmiecajmy sobie głów…”. Uwaga do historii: Charalambides przypisuje wynalezienie funkcji tworzących Laplace'owi, natomiast według Wikipedii metodę wprowadził de Moivre w 1730 roku, a nazwa „funkcja tworząca” pochodzi od Laplace'a (patrz komentarz w rekurencje/zaleznosc-rekurencyjna.md); przy okazji sekcji „Historia” (Charalambides, s. 223) warto to rozstrzygnąć. %%

## Zawartość

- [[dzialania-na-funkcjach-tworzacych|Działania na funkcjach tworzących]]: kombinacje liniowe, przesunięcie, różniczkowanie, całkowanie, złożenie i splot.
- [[proste-ciagi-i-ich-funkcje-tworzace|Proste ciągi i ich funkcje tworzące]]: lista gotowych funkcji tworzących, sumy częściowe oraz zestawienie wzorów z liczbami Stirlinga i Eulera.
- [[rozwiazywanie-rekurencji-funkcjami-tworzacymi|Rozwiązywanie rekurencji funkcjami tworzącymi]]: ciąg Fibonacciego i rekurencje liniowe o stałych współczynnikach.

Funkcje tworzące pojawiają się też w innych notatkach: w [[partycje|partycjach]] (iloczyny nieskończone), w [[liczby-catalana|liczbach Catalana]], w [[liczby-bella|liczbach Bella]] (wykładnicza funkcja tworząca), przy [[nieporzadki|nieporządkach]] oraz w zadaniu o układaniu cegieł w [[zadania-domino|zadaniach o układaniu domina]].
Rekurencjami zajmuje się osobna notatka: [[zaleznosc-rekurencyjna|Równania rekurencyjne]].

## W przygotowaniu

- Problem rozmieniania monet (ang. *money changing problem*): Wilf^[ [[wilf1994|Wilf (1994)]], s. 96 ]; „przewodnik” (ang. *conductor*); twierdzenie (I.) Schura: $(a-1)(b-1)$. Zliczanie sposobów wypłaty zadanej kwoty pokazuje przykład w notatce o [[partycje-z-ograniczeniami#Wybrane składniki|partycjach z ograniczeniami]].
- Wykładnicze funkcje tworzące i wzór wykładniczy (szkic o „kartach, taliach i rękach” czeka na dokończenie).
- Funkcje tworzące momenty: Charalambides^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 215–219 ].
- Wielowymiarowe funkcje tworzące: Charalambides^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 219–223 ].
- Historia funkcji tworzących: Charalambides^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 223 ].
- Metoda *snake oil* (tak nazywa ją Wilf), która często daje zadziwiająco proste dowody: Aigner^[ [[aigner2007|Aigner, A course in enumeration]], s. 106 ].

%% W LaTeXu punkty „Funkcje tworzące momenty” i „Wielowymiarowe funkcje tworzące” były osobnymi sekcjami zawierającymi tylko odwołanie do Charalambidesa; „Funkcje tworzące momenty: s. 215” powtarzało się w sekcji „W przygotowaniu” (połączone w jedno). Komentarz „% wykładnicze” z LaTeXa zinterpretowany jako zapowiedź sekcji o wykładniczych funkcjach tworzących. Zdanie o snake oil było po angielsku: „This method (called snake oil by H. Wilf) often provides amazingly simple proofs” (Aigner, s. 106). Przy problemie rozmieniania monet notatka z LaTeXa brzmiała „Conductor. Twierdzenie (I.) Schura: (a-1)(b-1)”; liczba (a-1)(b-1) jest najmniejszą taką liczbą, że każda liczba całkowita od niej większa lub równa jest postaci ax+by z x, y ≥ 0, gdy a i b są względnie pierwsze (sprawdzone numerycznie dla a, b ≤ 13), ale atrybucja twierdzenia do Schura nie została sprawdzona, więc zachowano tekst oryginału. %%
%% TODO (osoby): brakuje notatki w osoby/ dla pierre-simon-laplace. %%
%% Szkic z LaTeXa „Karty, talie, ręce” (w LaTeXu zakomentowany w całości, poza tytułem rozdziału i zdaniem „Dany jest zbiór P obrazków”), przepisany bez znaków komentarza:
- Karta C(S, p) to para złożona ze skończonego zbioru liczb naturalnych S (etykiet) oraz obrazka p ∈ P; ciężar karty to |S|. Kartę ciężaru n nazywa się standardową, jeśli S = [n].
- Ręka H to zbiór kart, których etykiety tworzą rozbicie zbioru [n] dla pewnego n (sumy ciężarów kart); n to ciężar ręki.
- Przeetykietowanie karty C(S, p) zbiorem S' jest określone, gdy |S| = |S'|, i daje kartę C(S', p).
- Talia D to skończony zbiór standardowych kart tego samego ciężaru, z których każda ma inny obrazek; ciężar tych kart to ciężar talii.
- Rodzina wykładnicza F to kolekcja talii D_n, gdzie D_n ma ciężar n. Nazwa bierze się stąd, że jeśli n-ta talia ma d_n kart, to D(x) = Σ d_n x^n / n! jest wykładniczą funkcją tworzącą ciągu (d_n), czyli „enumeratorem talii” tej rodziny.
- Pytanie. Dla rodziny wykładniczej F niech h(n, k) oznacza liczbę rąk o ciężarze n i k kartach, z których każda jest przeetykietowaniem pewnej karty z pewnej talii z F (można powtarzać). Czy h(n, k) wyraża się przez d_i? Enumerator rąk to H(x, y) = Σ_n Σ_k h(n, k) x^n / n! · y^k; H(x, 1) skracane jest do H(x).
Odpowiedź (moja; sprawdzona zliczaniem rąk dla rodziny z d_1 = 2, d_2 = 1, d_3 = 3, d_4 = 2 i n ≤ 9; wymaga d_0 = 0): H(x, y) = exp(y D(x)), czyli h(n, k) = (n! / k!) [x^n] D(x)^k oraz H(x) = exp(D(x)) (wzór wykładniczy). Przypadki szczególne: d_n = 1 daje liczby Stirlinga II rodzaju (to wzór (7.54) z notatki o prostych ciągach), a d_n = (n−1)! liczby Stirlinga I rodzaju (wzór (7.55)). W LaTeXu pytanie nie miało odpowiedzi; poprawiono literówki „relabelowaniej” i „DECK ENUMERATOREM”. %%
