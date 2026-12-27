# Teoria grafów

**Teoria grafów** to dział matematyki, w którym bada się grafy.

## Wzór Cayleya

Drzew na $n$ etykietach jest $n^{n-2}$, patrz Lovász^[ [[lovasz1993|Lovász, Combinatorial Problems and Exercises]], s. 33, 34 ] oraz Riordan^[ [[riordan1978|Riordan (1978)]], s. 128 ].
Wynik ten jest znany jako **wzór Cayleya** (ang. *Cayley formula*).
Lovász przedstawia kilka sposobów na udowodnienie go w formie ćwiczeń.

%% Wzór sprawdzony zliczaniem drzew na n etykietach dla n = 2, …, 7. %%

## W przygotowaniu

- Drzewa ukorzenione i lasy: [[wilf1994|Wilf (1994)]], s. 102, 103.
- Wielomiany grafów, w tym wielomian Tutte'a: Aigner, od s. 393.
- Wielomian chromatyczny.
- Kod Prüfera, który daje jeden z dowodów wzoru Cayleya.
- Twierdzenie Kirchhoffa o liczbie drzew rozpinających.
- Gąsienice, czyli drzewa, z których po usunięciu liści zostaje ścieżka.

%% Cztery ostatnie punkty były w LaTeXu tylko hasłami na okładce, bez treści i bez źródła. Na okładce stało „prawo Kirchhoffa”; zinterpretowane jako twierdzenie o drzewach rozpinających (matrix tree theorem), do potwierdzenia. %%

%% Notatki z LaTeXa o wielomianach grafów (wcześniej były w pliku o partycjach, pod sekcją „Partycje płaszczyzny”; w LaTeXu stoją pod „Teorią grafów”):
Aigner s. 393 i kolejne:
- counting polynomials
- Tutte polynomial of graphs
- restriction/contraction
- At first sight, the polynomial depends on the order in which we delete the edges. It was Tutte's great discovery that in fact, it does not; we always get the same polynomial! This phenomenon will be a recurrent theme for the other polynomials we are going to study.
- niezmiennik Tuttego-Grothendiecka
- the flow polynomial
BEST theorem: The following wonderful result generalizes this to arbitrary directed Eulerian graphs. It is called the BEST theorem after its authors de Bruijn, van Ardenne-Ehrenfest, Smith, and Tutte.
Graf K3,3 nie jest planarny: Aigner, ćwiczenie na s. 465.
Ising problem, Onsager.
Aigner, s. 491 => https://oeis.org/A005130 => atomy tlenu i wodoru. %%
