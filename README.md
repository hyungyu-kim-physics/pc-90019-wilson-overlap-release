# PC-90019 · Wilson kernels and overlap Weyl measures

[Technical note](submission/PC-90019-Final-Technical-Note.pdf) · [LaTeX](submission/PC-90019-Final-Technical-Note.tex) · [BibTeX](submission/PC-90019-References.bib) · [Proof](proof.md) · [Checks](check_output.txt) · [Development](log.md) · [Disclosure](PROVENANCE.md)

Partial result for [Physics Commons #11](https://github.com/OpenRSI-Foundation/physics-commons/issues/11). For arbitrary finite-dimensional unitaries on a common non-spin factor, the Hermitian Wilson kernel at unit mass and Wilson parameter one satisfies

$$
H^2\ge\left(1-2\sum_{i<j}\lVert[T_i,T_j]\rVert\right)I.
$$

For the isospin-3/2 overlap measure on the binary four-torus we obtain a sufficient represented cutoff of 0.059 for every spin sign and every gap floor in (0,1), increasing to 0.05925 for floors at least 0.587. For positive rectangular periods the cutoff is $1.21/A$, with $A=\sum_{i<j}\max(2,L_i)\max(2,L_j)$. The strict field tests hold throughout. The sharp threshold remains open.

## Reading the proof

| Question | Technical note | Supporting computations |
|---|---|---|
| Why does the spin term cancel? | Theorems 1–2, §2, Appendix A | collective.py, cyclic.py, corner.py |
| How is the 24-path average controlled? | §3, Lemma 2, Appendix B | young.py, symm.py |
| Why does the measure exist on every component? | §§4–5, Theorem 3 | Written argument |
| How much do optimized older tests give? | §6 and [comparison](Literature.md) | scalar.py, verify.py |

## Reproduction

Use Python 3.12 with a clean environment. The short check uses only the standard library.

~~~sh
sha256sum -c SHA256SUMS
python3 -I submission/quick_check.py
python3 -m pip install -r requirements.txt
python3 -I verify.py
~~~

The full command includes the short checks and all programs in checks/. It needs no network after installation. The two diagnostic suites each have 1,200 cases. The second uses dense 256-dimensional matrices and can take several minutes. Compare the PASS messages with check_output.txt. Last digits of floating-point results and version lines may differ. See [checks/README.md](checks/README.md) for exact certificate locations. No official checker is provided for this problem.

To rebuild with a standard TeX Live installation, work in a copy of submission/ and run pdflatex PC-90019-Final-Technical-Note, bibtex PC-90019-Final-Technical-Note, then the same pdflatex command twice. Keep the bibliography beside the source. The supplied PDF is the typeset reference.

## Evidence and supplementary checks

See the [discovery index](trace/discovery-index.md) for the path from RC1 through RC2 to RC3. The following optional commands check the earlier RC2 certificate and the later plane and endpoint comparison. The main command above remains the verification suite for the paper.

~~~sh
python3 -I trace/experiments/rc2/rc2_certificate.py
python3 -I trace/verification/referee.py.txt
~~~

Compare [RC2 output](trace/verification/rc2-replay.txt) and [plane test output](trace/verification/referee.log). Other historical scripts stored as text are documentary snapshots, including unfinished trials.
