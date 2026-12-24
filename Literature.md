# Comparison of sufficient conditions and obstructions

Scope of the 24 December 2026 review. The [statement](https://github.com/OpenRSI-Foundation/physics-commons/issues/11), all-state issue search and [official problem page](https://openrsi.foundation/openrsi-physics/commons/p/PC-090019/) identify three accepted solutions. The public issue decisions say AI-checked. This does not establish expert verification. Literature and issue searches cannot exclude unindexed or concurrent results.

Throughout the table the group is SU(2), the representation is the symmetric cube, $r=M=1$, and $h$ refers to the full Hermitian gap. Every spin sign is allowed. Defects are measured in the symmetric cube unless stated. Write $L=\max L_i$, $A=\sum_{i<j}\max(2,L_i)\max(2,L_j)$, $B=\sum_{i<j}(L_iL_j-1)$.

| Source | Geometry and floors | Conclusion |
|---|---|---|
| [Yuan](https://arxiv.org/pdf/2612.01398), Theorem B, Remark 4.6, Eqs. 2.4–2.5 | rectangular, small field, restrict to any floor | Sufficient doublet defect below $1/(300C_B)$ in the paper's notation. The same numerical represented bound suffices since weights include $\pm1$. For a sufficient test on the small branch, one may impose $2\arcsin(\delta/2)/3<2\arcsin(1/(600C_B))$ with $\delta<1$. This is a volume-independent comparison. |
| [Chen #767](https://github.com/OpenRSI-Foundation/physics-commons/issues/767) | rectangular, all floors | $1/(1024L^2)$ lower bound and the five binary upper witnesses below |
| [Zhang–Cui #1659](https://github.com/DelicateNorman/pc-90019/blob/e70d0e79fe5993f780572ab0c91b203864265230/proof.md) | rectangular, all floors | $75/(64A)$, binary $25/512$. Their condition (2) can give a stronger bound. |
| [Ma #5323](https://github.com/OpenRSI-Foundation/physics-commons/issues/5323) | binary, $0<h\le.015$ | Upper bound .787293 by a field with 129 negative eigenvalues. Published certificate reported here without a fresh ball-arithmetic replay. |
| Present | rectangular, all floors | $1.21/A$, binary .059 and .05925 if $h\ge.587$. Take the larger of applicable results. |

Chen's five pairs (floor through, strict upper bound), from the pinned Proof.md linked in proof.md, are (.000208233052, .811794995688), (.015091740315, .824542632796), (.050140857714, .860299401783), (.100049613514, .948815057394), (.115173916207, .994501846579). At a given floor take the smallest eligible upper bound including Ma's. The strict defect test excludes the obstructing configuration at its own defect. No sharp endpoint follows.

## Optimizing the published comparison

Maximize $e\le4/(3A)$ subject to
$Be\le\max(h,\sqrt{1-6(1+\sqrt2)e})+\sqrt{1-3Ae/4}$.
Both branches have decreasing slack, apart from possible endpoint equality. Test the cap first, otherwise use the unique root. Section 6 gives the closed binary formula and verify.py brackets the floor-independent root. Uniformly in the floor, .059 improves the displayed binary constant by 20.832 percent and the optimized low-floor value by about 20.4 percent. No claim of improving every application of that test on other periods is intended.

The uncorrected quartic in Section 2 already refines the old linear estimate. It is inherited algebra, and its scalar test at $u=.224$ still succeeds. The signed correction instead exploits how different squares share spin variables. In [Neuberger](https://arxiv.org/pdf/hep-lat/9911004), pp. 11–12, $H(-1)$ corresponds to this kernel. The costs per unordered plane are respectively $2+\sqrt2$, $1+\sqrt2$ in Zhang–Cui §2, and 2 here. The last inequality applies even to arbitrary finite unitary tuples. The spectral comparison uses a generally nonunitary average. Neither method relies on finding a zero or on a numerical minimizer. Claims of priority are limited to these comparisons.

## Using the exact inherited quartic

A stronger comparison than simply maximizing condition (2) is possible. Replace its binary seam term by $\sqrt{1-6y(4e)}$, where $-y(u)$ is the negative root in Section 2. For the original comparison cost 18 and the same original-field estimate, the low-floor crossing lies between .049177937085789 and .049177937085790. With cost 10.743 it lies between .054960947848379 and .054960947848380. The scalar seam term itself reaches zero between .056051745575932 and .056051745575933. For any higher floor, test the ceiling first and otherwise solve the decreasing-slack equation with the maximum as before. These are bounds for the spectral test. Reusing it beyond 1/18 also requires the extended orientation argument in Section 5. The new .059 exceeds even that scalar ceiling. See scalar.py for exact rational bisection and square-root enclosures. This optimization does not exhaust possible new proofs based on the same local matrix.
