# Reguła mnożenia

**Reguła mnożenia** mówi, że jeśli zbiór $S$ jest iloczynem kartezjańskim zbiorów $S_1, S_2, S_3, \ldots, S_n$ (niekoniecznie rozłącznych), to
$$
|S| = \left|\prod_{k=1}^n S_k\right| = \prod_{k=1}^n |S_k|.
$$
Zbiór $S$ składa się z uporządkowanych $n$-krotek $(a_1, a_2, \ldots, a_n)$, gdzie $a_k \in S_k$.

Regułę opisują Charalambides^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], s. 17–21 ] oraz Chen i Koh^[ [[chenkoh1992|Chen, Koh, Principles and techniques in combinatorics]], s. 3–6 ].

%% Etykieta w LaTeXu: rule_of_product. Indeks: reguła mnożenia. W LaTeXu było „iloczynem kartezjańskim być może rozłącznych zbiorów”; zinterpretowane jako „niekoniecznie rozłącznych” (zbiory w iloczynie kartezjańskim nie muszą być rozłączne). %%

## Przykłady

Z portu czarnych fok, znanego z szemranych handlarzy i piratów, którzy nie zadają pytań, można przedostać się na diabelski atol jedną z trzech tras: przez zatokę krzywych masztów, lagunę wielorybników lub fiord plądrowników.
Z atolu zaś prowadzą dwie dalsze drogi donikąd: przez zalew pomorski albo przedmorski, gdzie tylko najlepsi nawigatorzy potrafią znaleźć bezpieczny kurs.
Zatem z portu donikąd można się dostać na $3 \times 2 = 6$ sposobów.

Większość poważnych tekstów o kombinatoryce udaje, że ten przykład nie istnieje i przechodzi od razu do sensownych zastosowań reguły mnożenia, takich jak przykład 1.4 u Charalambidesa^[ [[charalambides2002|Charalambides, Enumerative combinatorics]], przykład 1.4 ]:

Skończony ciąg zer i jedynek nazywa się **słowem** nad **alfabetem** $\{0, 1\}$ (albo słowem binarnym), a **długością** słowa nazywa się liczbę wyrazów tego ciągu.
Ile jest wszystkich słów binarnych długości $n$?
Reguła mnożenia mówi, że należy przyjąć $S_1 = S_2 = \ldots = S_n = \{0, 1\}$, żeby znaleźć
$$
|S| = \prod_{k=1}^n |\{0, 1\}| = 2^n.
$$

%% Etykieta w LaTeXu: power_set_cardinality (przykład ze słowami binarnymi). %%
