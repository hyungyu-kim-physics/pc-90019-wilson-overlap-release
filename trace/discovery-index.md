# From the final results to the surviving evidence

All times are UTC on 24 December 2026. The displayed seconds are abbreviated. Follow each link for the literal recorded clock, inputs and returns. The first record establishes that a formula was present by that point in the record. It cannot date the preceding idea. Section numbers refer to the [final paper](../submission/PC-90019-Final-Technical-Note.pdf), not the six-page draft.

## A. Signed spin cancellation · §2, Theorem 1

[09:16:58, s0](original/revision.jsonl#L1) builds the signed diagonal and scans the lowest eigenvalue. It is a precursor. [s1–s4](original/revision.jsonl#L2-L5) vary the multiplier and read the polynomial tests. The first explicit full site cancellation located is in [s12, 09:20:56](original/revision.jsonl#L12), after the common cap replacement. The early cost test [s8](original/revision.jsonl#L8) uses the uniform coefficient but does not explain the cancellation. See the [later plane test](verification/referee.log). No separate record of the first conceptual inference survives.

## B. Four arbitrary unitaries · §1, Theorem 1 and §2

[s12](original/revision.jsonl#L12) proves the uniform lattice bound. [s36, 09:28:35](original/revision.jsonl#L20) explicitly changes to separate caps, identifies the commutator norm and takes all periods one. [s37](original/revision.jsonl#L21) shows the edited text. No earlier separate derivation of this generalization or failed attempt was located. Compare [the diagnostic](../checks/PC90019-independent.py) and [its output](../check_output.txt). Numerical samples cannot prove universality.

## C. Positive corner correction · §2, Lemma 1, Theorem 2 and Appendix A

[Corner 2–4](original/corner.jsonl#L2-L4) give the scalar precursor and an independent phase calculation. [s0, 09:16:58](original/revision.jsonl#L1) is the earliest retained direct signed search. The [topology summary](experiments/topology-summary.md) mentions an earlier idea, with sampled times only. [s2](original/revision.jsonl#L3) starts a parametric determinant without a preserved terminal answer. Compare [failed coefficient choices](experiments/topo_sym.out), [the global pair](experiments/top2.out), [the first fixed cap](experiments/top3.out) and [the three-cap run](original/revision.jsonl#L9). [s12](original/revision.jsonl#L12) gives the proof and [s25](original/revision.jsonl#L14) checks a second phase convention with a deleted-spin control. The coefficient 4.218 is used only at the certified caps with all lengths at least two.

## D. Directed primal and dual · §3 and Appendix B

[05:40:29 onward](original/initial.jsonl#L31-L44) records the initial scalar search and the subsequent spin-resolved 10.8 estimate. [09:16:17, Young 2](original/young.jsonl#L2) optimizes the ordered and symmetrized envelopes. The ordered optimizer reports False for success. Its approximate value is only a lead. [Young 3–5](original/young.jsonl#L3-L5) develop the dual from multipliers, check rational witnesses and write the argument. The certified interval concerns this family of weights only. See [the checks](../checks/young.py) including corruptions and [the contemporaneous output](experiments/young-output.txt). Missing intermediate inputs are addressed in [limitations](limitations.md).

## E. Averaged transport · §3.1 and Appendix B

The symmetric surrogate appears in [Young 2, 09:16:17](original/young.jsonl#L2). [Young 5](original/young.jsonl#L5) distinguishes it from the ordered result. [Young 8, 09:18:42](original/young.jsonl#L8) checks the exact order average. [Young 9, 09:19:09](original/young.jsonl#L9) writes the averaged operator and the two-copy argument. This handles the loss of unitarity and self-adjointness of the comparison error. [s13](original/revision.jsonl#L13) incorporates the proof. See [the later lattice diagnostic](../checks/transport_trials.py).

## F. Least singular value · §3.1

[Young 8, 09:18:42](original/young.jsonl#L8) evaluates the inversion moments, ending at 67/6. [Young 9](original/young.jsonl#L9) gives the variance identity and its factor 1/2. [s9](original/revision.jsonl#L9) uses the resulting 67/12. No record of a failed variance bound was located. [symm.py](../checks/symm.py) checks the moments and the supplied [independent diagnostic](../checks/PC90019-independent.py) uses a second enumeration.

## G. Sylvester comparison · §3.1, Lemma 2

[Young 9, 09:19:09](original/young.jsonl#L9) already contains the opposite-sign equation, the decaying semigroups, the sum of gaps and both injections. [s9](original/revision.jsonl#L9) reads the note and [s13](original/revision.jsonl#L13) gives the manuscript proof. The earlier search for this argument is missing. The [orientation note](experiments/topology.md) addresses the geometric application. The matrix argument is checked in writing. Lattice tests alone do not establish the bundle statement.

## H. The binary cutoffs · §1, Theorem 3 and §3.1

The [earlier 47/800 test](experiments/collective.out) used 10.743. [s9, 09:19:22](original/revision.jsonl#L9) tests .059 and .05925 with the averaged cost. [s12–s13](original/revision.jsonl#L12-L13) state and justify the floors. [s26–s30](original/revision.jsonl#L15-L19) retain a failed bracket for the earlier literature comparison, a higher-precision solve, the edit and the successful output. That failure concerned the earlier root, not either new endpoint. [Later exact elimination](verification/referee.py.txt) checks both thresholds independently of the rounded square-root bounds.

## I. Rectangles · §1, Theorem 3 and §§4–5

[Corner 4, 09:17:01](original/corner.jsonl#L4) flags length-one multiplicity. [s12, 09:20:56](original/revision.jsonl#L12) first states 1.21/A in the retained material. [s13](original/revision.jsonl#L13) counts repeated slots and uses concavity. [s26 and s29](original/revision.jsonl#L15-L18) contain the endpoint tests and the comparison pass. No parameter search for 1.21 was found. [Later exact checks](verification/referee.log) include repeated sites, without checking every rectangle.

## How the three drafts are related

1. **RC1.** The [first run](original/initial.jsonl#L31-L44) used site ratios and a spin-resolved cost 10.8. Its binary sufficient values were 0.054586 uniformly and 1/18 for floors at least 0.6.
2. **RC2.** The [surviving supplement](experiments/rc2/mathematical-extract.md) treats a finite defect in the uncorrected corner polynomial and gives independent directed ratios with cost 10.743. Its 45 integers are a feasible witness, with no dual optimality claim. At U = 2/9 the squared seam gap is at least 437/50000. The four rows include an intermediate 0.05492, then 0.05495 uniformly, 1/18 for floors at least 0.507 and 0.056 from 0.573. See [replay](verification/rc2-replay.txt). These artifacts document predecessors of C, D and H. Their date cannot place an individual discovery on the event clock.
3. **RC3.** The search began with the stated RC2 targets, while the files themselves were missing from that workspace. [The corner check](original/corner.jsonl#L2-L4) and [a fresh optimization](original/young.jsonl#L2-L5) therefore used separate calculations. Signed loading, the plane estimate and averaged transport led to the final uniform 0.059 and the 0.05925 result from 0.587. The arbitrary-period result is in I. Earlier bounds describe the progression and do not replace the final theorem.
