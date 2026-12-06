# Wariacje

**Wariacja** to ciąg elementów wybranych ze zbioru, jak u Aignera^[ [[aigner2007|Aigner, A course in enumeration]], s. 10 ].
Dokładniej, dowolny ciąg długości $r$ różnych elementów wybranych ze skończonego zbioru $A$ mocy $n$ nazywa się **$r$-wariacją (bez powtórzeń)**.
Gdy $n = r$, jest to [[permutacje|permutacja]].

Na przykład jest sześć 2-wariacji zbioru $\{a, b, c\}$: $(a, b)$, $(a, c)$, $(b, a)$, $(b, c)$, $(c, a)$, $(c, b)$.
W ogólnym przypadku wszystkich $r$-wariacji jest
$$
\frac{n!}{(n-r)!} = {n \choose r} \cdot r!,
$$
co oznacza, że wystarczy wybrać [[kombinacje|kombinację]] $r$ elementów i ustawić je w ciąg na jeden z $r!$ sposobów.

Dowolny ciąg długości $r$, którego wyrazy wybrano ze skończonego zbioru $A$ mocy $n$, nazywa się **$r$-wariacją z powtórzeniami**; wyrazy ciągu mogą, ale niekoniecznie muszą być różne.
Na przykład jest dziewięć 2-wariacji z powtórzeniami zbioru $\{a, b, c\}$: $(a, a)$, $(a, b)$, $(a, c)$, $(b, a)$, $(b, b)$, $(b, c)$, $(c, a)$, $(c, b)$, $(c, c)$.
Ogólnie $r$-wariacji z powtórzeniami jest $n^r$ (patrz [[regula-mnozenia|reguła mnożenia]] i [[zliczanie-funkcji|zliczanie funkcji]]).

%% Dopisane: wyjaśnienie wzoru n!/(n-r)! = C(n,r) r! oraz wzór n^r dla wariacji z powtórzeniami (w LaTeXu tylko przykład z dziewięcioma wariacjami). Oba przykłady (sześć i dziewięć) sprawdzone zliczaniem. Pierwsze zdanie notatki („Są jeszcze wariacje (jak u Aignera, s. 10)”) przeredagowane. %%
