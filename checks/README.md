# Certificate index

All certificate inputs are literals in source. No download or optimization is needed.

- young.py contains integer arrays R, M and C. It counts 64 directed links and checks the primal site inequalities and an integer-square-root dual lower bound. Five damaged inputs must fail.
- symm.py contains the six averaged ratios and checks every site with rational arithmetic. PC90019-independent.py independently checks 576 ordered permutation pairs at each support size and the averaged site costs.
- collective.py encodes the two linear multipliers and three fixed-cap polynomial tests. cyclic.py uses a real Pauli pair and a different phase placement, checks the coefficient table in Appendix A and rejects a missing spin term.
- corner.py checks the uncorrected determinant, flat rank, a deleted-edge control and rational brackets. Its four families across 16 spin signs are numerical checks.
- scalar.py bisects the inherited quartic with rationals. The root driver verify.py checks the cutoff slack, concave comparison endpoints and the earlier optimized root.
- PC90019-independent.py also checks the Wilson inequality numerically at dimensions 2, 3 and 5. transport_trials.py separately tests random site gauges, perturbed diagonal backgrounds and seam comparisons on the binary torus. Both use seed 90019 with different ensembles. Neither samples the full space or certifies sharpness.
