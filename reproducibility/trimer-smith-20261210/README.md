# Trimer coverings of the BCC lattice: integer structure of the pair-move relations

Status: 20 December 2026. Exact computer algebra on a synthetic lattice model; no measured data, not peer reviewed,
AI-generated. Written by one AI role (Claude). The argument was read by two other AI models (Codex on 11 and 20 December,
a model run through the Antigravity command-line tool on 20 December; three rounds on 20 December). They followed the algebra and the site symbols by hand
and **could not run code**; their remarks are incorporated. Separately, a fresh role with its own code and without target
values recomputed the catalogue, the symbol and Smith forms; all values agree (see "Independent recomputation"). Treat
the statement as a computer-assisted claim, not as an established theorem. The paper draft containing it is in
[`model-lab/papers/trimer-bcc-v0.4`](../../model-lab/papers/trimer-bcc-v0.4/README.md) (Proposition "integral structure
and Smith factors" and the corollary after it).

## Setting

Sites: the body-centred cubic lattice, periodic box of side L (2L³ sites). Triangles ("trimers"): two next-nearest
neighbours on the same sublattice together with a common nearest neighbour (24L³ triangles). A hexad is a six-site set
that splits into two disjoint triangles in k ≥ 2 ways; each pair of splittings is a pair move. The matrix D₂(L) has one
row `1_{z_j} − 1_{z_0}` per hexad and further splitting. Its translation-invariant form is a 90 × 24 matrix S over the
Laurent ring Λ = ℤ[x^±1, y^±1, z^±1] (`data/symbol_S.json`: 90 rows, each a list of
`[class, j, triangle type, [ux, uy, uz], sign]`).

## Claim

Let M = Λ²⁴ / rowspace(S) and 𝔪 = (3, x−1, y−1, z−1).

1. M is isomorphic to a submodule J ⊂ Λ² with Λ²/J ≅ Λ/𝔪 = ℤ/3 (translations act trivially on the quotient).
2. For every L ≥ 1 the cokernel of the periodised symbol is ℤ^(2L³) ⊕ (ℤ/3)³. The torsion is
   Tor₁(ℤ/3, Λ/(x^L−1, y^L−1, z^L−1)), one copy of ℤ/3 per translation direction.
3. So the nonzero Smith invariant factors are 1 and exactly 3, 3, 3: no prime other than 3, and 3-adic exponents
   (1, 1, 1) also when 3 divides L.

For the catalogue matrix D₂(L) built directly from the lattice this needs that its integer row space equals that of the
periodised symbol. That is checked hexad by hexad for L = 4, 5, 6 (see below) and expected for all larger boxes, where
hexads cannot wrap; L ≤ 3 is excluded.

What the ℤ/3 is: the two columns of Q are the site-incidence of the triangle types on the two sublattices. So, over Λ, a
finite integer combination of triangles is a combination of pair moves exactly when it covers every site with net weight
zero, and ℤ/3 is the total number of sites modulo 3 (every triangle has three sites). **Correction, 11 December 2026:**
until then this sentence said "sites on A minus sites on B, modulo 3". That is wrong in the geometric site coordinates
(a triangle with two A sites and one B site would have value 1); the difference form holds only in the coordinates of Q,
which differ from the geometric ones by (a, b) ↦ (a, yz·b − a). The error was found by the second reading. On the torus the three torsion classes are detected by the
three winding functionals (one per direction); a torsion class is a chain of triangles carrying one site once around the
box.

## What the scripts check

All scripts are plain Python 3 (numpy, sympy), single core. Most finish within a few minutes; the catalogue control for
L = 5 and the periodised control for L ≥ 7 take longer (tens of minutes).

| Step | Command | Result recorded on 10 Dec 2026 |
|---|---|---|
| Unit-pivot elimination over Λ | `python3 code/elim.py data/symbol_S.json P.pkl` (a third argument writes the pivot log, as in `data/elim_protokoll.json`) | 19 unit pivots; residual P: 43 distinct rows × 5 columns |
| Module structure at 𝔪 | `python3 code/struktur.py P.pkl data/symbol_S.json` | all entries of P(1,1,1) divisible by 3; image of the rows in 𝔪Λ⁵/𝔪²Λ⁵ has rank 6; rank of S(1,1,1) is 22 over ℚ and 19 mod 3 |
| Search for Q with PQ = 0 | `python3 code/nullraum.py P.pkl 0 1 Q.pkl` | one solution with exponents in {0,1}; a second one with range −1..1 |
| Proof inputs | `python3 code/beweis_struktur.py P.pkl 10 9` | PQ = 0 exactly; the 2×2 minors of Q generate 𝔪; (x−1)³, (y−1)³, (z−1)³ lie in the 3×3 minor ideal of P modulo 3 |
| A power of 3 in the minor ideal | `python3 code/minoren.py P.pkl rows.pkl` then `python3 code/ganzzahl.py rows.pkl 6 14 ganz.pkl` | 1 = Σ cᵢ gᵢ over ℚ with common denominator 27 |
| Control: periodised P | `python3 code/smith3.py P.pkl 1,2,3,4,5,6 2,5,7` | rank 3L³ and exponents [1, 1, 1] for every L (also run for L = 7, 8, 9; L = 9 takes about 25 minutes) |
| Control: catalogue from the lattice definitions | `python3 code/katalog_kontrolle.py 4,5 2` | L = 4: 1405 unit factors and 3 factors of valuation 1 at the prime 3, rank mod 2 = 1408; L = 5: 2747 and 3, rank mod 2 = 2750 |
| Q is the site incidence | `python3 code/platzsymbole.py data/symbol_S.json` | 24 triangle types re-enumerated from the lattice; S·m_A = S·m_B = 0 in all 90 rows; q₁ = m_A, q₂ = yz·m_B − m_A |
| Windings and the torsion | `python3 code/windungen.py 4,5,6` | the three winding functionals are conserved modulo 3 and, together with site functions and the constant, span the whole mod-3 kernel (dimension N + 3) for L = 4, 5, 6 |
| Catalogue versus periodised symbol | `python3 code/bruecke.py data/symbol_S.json 3,4,5,6` | identical hexads and decomposition sets for L = 4, 5, 6 (4992, 9750, 16848 hexads); L = 3 has 108 wrapping hexads only in the catalogue |
| Explicit winding elements for every L | `python3 code/windung_delta.py 4,5,6,7,8` | for each axis a chain δ_a of triangle differences with zero site content and zero coefficient sum; winding matrix w_a(δ_b) = 2·identity mod 3 for every L tested (added 11 Dec) |
| Windings, further sizes | `python3 code/windungen.py 7,8` | conserved modulo 3; dimension N + 3 (689 and 1027) (added 11 Dec) |
| **End-to-end check (added 20 Dec)** | `python3 code/kette.py data/symbol_S.json data/elim_protokoll.json data/zertifikat_S4.json` | with its own arithmetic and no library: 24 triangle types and site symbols from the lattice definition; S·Φ = 0 on all 90 rows; replay of the 19 unit pivots; P (43 × 5) equal row by row; Q equal to the site symbols; PQ = 0; rank 6; the certificates below multiplied out. Exit status 0 only if everything holds |
| Written-out certificate for the minor ideal (added 20 Dec) | `python3 code/zertifikat.py P.pkl zert.json` then `python3 code/pruefe_zertifikat.py P.pkl zert.json` | 27 = sum of 21 minors times integer coefficients and Laurent monomials; modulo 3 the cubes (x−1)³, (y−1)³, (z−1)³ with 4, 13 and 3 terms (`data/zertifikat_S4.json`). The certificates use only six rows of P, and those six rows alone already have rank 6 |
| Rank 6 by a second implementation | `python3 code/rang6_kontrolle.py P.pkl` | 6 |
| Second route to "3 is the only prime" | `python3 code/ideal27_kontrolle.py data/symbol_S.json 11 150` | 972 = 2²·3⁵ in the ideal; unit ideal mod 2, not mod 3 |

Why these inputs give the claim: PQ = 0 and I₂(Q) = 𝔪 give a surjection M → J with Λ²/J ≅ ℤ/3. Away from 𝔪 the minor
ideal of P is the unit ideal, so M is projective of rank 2 there and the surjection is an isomorphism. At 𝔪, the kernel
of Q is the first syzygy module of 𝔪 ⊕ Λ, minimally generated by six Koszul relations that stay independent modulo 𝔪²;
rank 6 and Nakayama's lemma give equality with the row space of P. Tensoring 0 → J → Λ² → ℤ/3 → 0 with the periodic
quotient ring gives the torsion.

## Limits

- One author role; readings by two other AI models, by hand and without running code. The earlier, simpler guess (torsion as a direct summand) was refuted by
  the rank in the second step (it would have required rank 12).
- All scripts share the same definitions of triangles and hexads; no computation tests the definitions.
- Independence of the windings from the site functions has an explicit argument for every L (the elements δ_a) and
  is computed for L = 4 to 8. Conservation of the windings modulo 3 is now proved in the paper for every L ≥ 4 (it was
  proved for L ≥ 6 and only computed for L = 4, 5 until 20 December).
- `kette.py` does not check that the symbol file contains all hexad classes, and not the comparison of catalogue and
  periodised symbol for L = 4; the independent recomputation below found the same 78 classes and the same comparison.
- That the symbol file lists all hexad classes is taken from the paper's earlier inputs and is not rechecked here.
- The mod-5 rank of the L = 5 catalogue did not finish within the time limit and is not reported.
- Kinematics only: nothing here says which phase a quantum trimer model on this lattice is in.

Related literature found on 10 December 2026 (abstracts and selected passages read, not reviewed in depth):
arXiv:2610.40596 (algebraic theory of abelian fractons: torsion modules over Laurent rings) and arXiv:2611.15845
(height field modulo 3 and Potts order on lattices including a BCC parent lattice). Comparison with the second paper (reading only, 10 December): not the same structure. There the windings are
integers (an integer height field, sectors labelled by ℤ³) and the 3 enters through the colouring "height modulo 3";
here no integer winding exists and the windings are genuinely ℤ/3-valued. The shared features are the lattice, one
winding per direction, and invariance under local moves.

Update of 10 December, late evening: site-incidence identification, windings, the L = 4 catalogue link and a
self-review of the proof were added (one step of the argument was made explicit; no error found). Still one author
role, still no independent reading.

Update of 11 December: second reading (see Status), correction of the ℤ/3 interpretation, fix of the summary line in
part (d) of `code/beweis_struktur.py` (it could have reported success without all three axes; the recorded run was
unaffected, rerun gives exponent 3 on each axis), the L = 4 comparison is now listed in the paper as a separate input,
and the winding elements δ_a were added.

## Independent recomputation (20 December 2026)

A fresh AI role (same model family as the author, separate context) was given only the two paper sections with the
definitions, no scripts and no target values, and wrote its own code. Caveat stated by that role: the two sections contain
a few result numbers, so it was not fully blind. Its numbers, all equal to ours:

| Quantity | L = 4 | L = 5 |
|---|---|---|
| sites, triangles, hexads (k = 2 / k = 4), rows of D₂ | 128, 1536, 4992 (4608 / 384), 5760 | 250, 3000, 9750 (9000 / 750), 11250 |
| rank of D₂ mod 2, 3, 5, 7, 2³¹−1 | 1408, 1405, 1408, 1408, 1408 | 2750, 2747, 2750, 2750, 2750 |
| invariant factors with 3-adic valuation 1 (higher: none) | 3 | 3 |
| rows violating winding conservation; dim of span(M, 1, w) = dim of the mod-3 kernel | 0; 131 | 0; 253 |

Symbol: 24 triangle types, 78 hexad classes (72 with two and 6 with four decompositions), 90 rows; S(1,1,1) has rank 22
over ℚ and 19 modulo 3. Exact Smith form over ℤ of the periodised symbol: L = 1: 1 (19 times), 3 (3 times); L = 2: 1
(173 times), 3 (3 times); L = 3: 1 (591 times), 3 (3 times). Periodised symbol and catalogue have identical hexads and
decomposition sets for L = 4 and 5. Not computed there: the full Smith form of the catalogue matrices for L = 4, 5 (only
the p-adic structure for p = 2, 3, 5, 7). That role's scripts are not part of this package.

Update of 20 December: three review rounds by two other models (found: the checker took the denominator from the
certificate file instead of fixing it to 27, a wrong cross-reference, several unstated steps; all fixed), the
end-to-end check, the certificate, the proof of winding conservation for L ≥ 4 (proposed independently by both reviewers),
and the identification of the windings as the dual basis of the three torsion classes. A Python cache file committed by
mistake on 11 December was removed.
