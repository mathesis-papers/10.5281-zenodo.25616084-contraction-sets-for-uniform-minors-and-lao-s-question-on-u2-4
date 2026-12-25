Contraction sets for uniform minors and Lao's question on U(2,4)
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Run tectonic note.tex with Tectonic 0.17.0, or run pdflatex note.tex twice.
All references are inline. In the linked LaoTransversalUniformMinor.lean,
has_uniform24_minor_iff proves the fixed-set equivalence in Corollary 1.
For fixed X, one disjoint C must meet the neighborhood count and work
for all six pairs. The matching can vary with the pair. Theorem 2,
Corollaries 3 and 5, Proposition 6, duality and sampling have written proofs.

Optional finite comparisons use Python 3.9 or newer with assertions enabled.
Run python3 check.py from this directory.
The first 16 rows count graph, nonempty X and rank choices and positive
cases for all labeled graphs with 1 to 4 left and 0 to 3 right vertices,
all ranks 0 through |X|-1. For 5 by 3, only four-element X and rank 2
are tested. Its row ends in 163840 27335.
The K6,3 row lists the witnesses for X = {1,2,3,4}. They are exactly
{5} and {6}. Their intersection fails the count and contracting both
vertices leaves rank one.
The deletions row ends in 531441 47524. It counts all labeled spanning
subgraph pairs H contained in G of size 4 by 3 and the pairs with equal
rank functions. The last four rows cover every labeled 4 by m graph,
0 <= m <= 3, every X (including empty) and every independent K outside X.
They count triples (graph, X, K), subsets preserving the minor summed
over triples, and subsets attaining the neighborhood bound summed over
triples. The last row ends in 266688 585876 397374.
Recursive enumeration computes matching ranks. An explicit maximum
matching and alternating search are compared with these ranks. The
tests include union and intersection closure of the equality cases.

For a reproducible Tectonic build set SOURCE_DATE_EPOCH=1798070400.
Expected SHA-256 of the output from python3 check.py (LF line endings)
bf8fdf5eb052ddb83d4554ada7e047a49749ace9738af198712b5b424f5a0b3b
