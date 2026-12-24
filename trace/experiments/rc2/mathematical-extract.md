# RC2 mathematical extract

This extract preserves the assumptions and mathematical sections of the dated supplement of 24 December 2026. It was supplied after the later work. The author of the request identifies it as AI-led work in another ChatGPT conversation. The original session is unavailable. Administrative and review passages are omitted. Section references in the extract are to [Zhang and Cui](https://github.com/DelicateNorman/pc-90019/blob/e70d0e79fe5993f780572ab0c91b203864265230/proof.md). The historical symbol z denotes a squared defect here. The checker uses z for a unit phase and r for its squared defect.

See the [adapted checker](rc2_certificate.py) and [replay output](../../verification/rc2-replay.txt). The zero floor in the calculations implements the uniform case by omitting the floor contribution.

We retain RC1's binary periodic torus, arbitrary spin signs, SU(2) isospin 3/2, r=M=1, strict defect and full gap tests. We use the baseline real orientation test, original-field gap, corner decomposition, path gauge and commuting orientation. This supplement gives two independent refinements. It does not require an extension of the original-field gap theorem.

## 1. Finite-defect gap for all noncommuting seams

Let U bound the six represented commutator defects of the four constant wrap holonomies. Set z equal to the squared defect of an individual eigenphase, so 0 ≤ z ≤ U² < 1. In the four-corner decomposition of Zhang–Cui §3, the characteristic polynomial of a spin block is x⁴ times

$$p_z(x)=x^4-4x^3+(4-z/2)x^2+2zx-z(36-z)/16.$$

The accompanying script reconstructs the two opposite-corner blocks and all four sides with the unit phase, and verifies this identity symbolically. For fixed y>0,

$$\partial_z p_z(-y)=-y^2/2-2y-9/4+z/8<0.$$

For z>0 there is exactly one positive root of p_z(-y) by Descartes' rule and the negative constant term. For z=0 the block is nonnegative. Thus p_{U²}(-y)>0 implies a uniform lower bound −y on every such corner block. Flat squares cost zero. For each of six planes there is exactly one double-wrap square incident at each site, since each binary coordinate is either the seam base or its successor. Summing the pulled-back bounds gives

$$H_{seam}^2\ge(1-6y)I.$$

In particular take U=2/9 and y=16521/100000. The polynomial value is 6485676307431675841/656100000000000000000000 > 0, so the squared gap is at least 437/50000. This includes equality of the defect bound and requires no underlying small-plaquette field. The full kernel gap itself is at least the square root. This improvement is consistent with asymptotic sharpness of the single-square linear bound at zero.

## 2. Directed Young weights

In the RC1 path gauge let x run from 0 to 15 and i from 0 to 3 in that nested order. Write k=x xor 2^i. The positive edge x→k has discrepancy at most δw, where w counts occupied higher bits plus twice bit i times the number of occupied lower bits, by the path swaps in §4. Both positive links with the same endpoints are included. For each edge with w>0 take an independent positive t. Young's inequality bounds its absolute quadratic contribution by

$$\delta w(t\|\Pi_i^+\psi_x\|^2+t^{-1}\|\Pi_i^-\psi_k\|^2).$$

Set P[x,i]=wt and M[k,i]=w/t with zero entries for zero weights. There is one assignment per slot. At each site the normalized spin coefficient is half the sum of (P+M)I+(P−M)γ_i over i. Clifford anticommutation gives the sufficient conditions

$$d=2K-\sum_i(P_i+M_i)>0,\qquad d^2>\sum_i(P_i-M_i)^2.$$

RC1 uses t=v_k/v_x. The new t values are the following integers divided by 10000, skipping zero w.

    34393 2908 3915 34446 32372 2903 25816 4370 21978 3089
    4419 4550 5437 6441 40298 36610 30510 2482 32687 26073
    5121 23814 2732 35086 4971 4199 5365 24902 7212 24396
    22748 3278 4926 4099 22535 5996 7180 19239 4396 5925
    7194 5198 6147 7141 8261

Numerical minimax search via SLSQP suggested these witnesses. Exact rational substitution verifies all 16 tests for K=10.743. By Hermiticity the norm distance is at most Kδ. No optimality assumption enters.

## 3. Measure consequences

Use U=4e by the four swaps. The contraction of §5 extends through e=0.056 directly. In the symmetric cube the fundamental eigenphases occur among the represented phases. Hence the fundamental commutator norm is at most U and the quaternion vector cross product norm at most U/2 ≤ 0.112 < 1/4. This bypasses the small-angle estimate of §5. Its leading-axis deformation therefore applies unchanged. The cross product never exceeds its initial magnitude q. The represented defect is 2 sin(3 arcsin q) on this interval and is increasing, so the new seam gap protects the whole deformation to commuting seams.

For each row below the script checks p_{16e²}(-y)>0 and

$$Ke<\max\{g_0,\sqrt{1-6(1+\sqrt2)e}\}+\sqrt{1-6y}.$$

| e | y | K | range of g₀ in (0,1) |
|---|---|---|---|
| 0.05492 | 0.16334 | 10.8 | all |
| 0.05495 | 0.16342 | 10.743 | all |
| 1/18 | 0.16521 | 10.8 | ≥0.507 |
| 0.056 | 0.16652 | 10.743 | ≥0.573 |

The norm distance is strictly below the sum of the two endpoint gaps. An interior kernel vector of the straight interpolation would have oppositely directed endpoint images with combined length at least that sum, a contradiction. Transport the commuting real orientation back through the seam deformation and this interpolation, then undo the continuous path gauge. By §§1 and 6 the zero current obeys Ward and all-loop integrability with vanishing locality norm. Thus each e is a lower bound for the corresponding threshold. These are sufficient examples only.
