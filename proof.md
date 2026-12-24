# Introduction

The sign of the Hermitian Wilson kernel selects the one-particle space of an overlap Weyl fermion. A spectral gap makes this space vary smoothly with the links. A further question concerns the phase of the many-body state around a closed path of gauge fields. For a single isospin-$3/2$ multiplet of $\mathrm{SU}(2)$ the relevant determinant line has a real structure, and a sign can in principle remain after transport around a loop. Yuan’s small-field construction (Yuan 2026, Theorem B and Remark 4.6) and finite-volume odd-index examples (Chen 2026; Ma 2026) leave a quantitative question. How large a plaquette defect can one allow while retaining a consistent choice of sign on every component?

We follow the comparison with flat connections developed by Chen (Chen 2026) and Zhang and Cui (Zhang and Cui 2026). First concentrate the coordinate holonomies on the wrapping links. These holonomies need not commute. Compare the original spectral space with the space for these seams, then deform the seam tuple to a commuting one. Both comparisons require control of the spectrum.

Two observations improve this construction. First, an indefinite local spin contribution can be retained until all squares incident to a site have been counted. This gives an operator inequality independent of the measure problem. Second, one can compare the two spectral spaces using an average of path transports. Although the average need not be unitary, its least singular value is sufficient for the comparison.

# 1. Wilson kernels and the measure problem

Let $T_1,\ldots,T_4$ be unitary operators on a common finite-dimensional complex space. They act trivially on the spin factor $\mathbb C^4$. For Hermitian Euclidean Clifford generators write $\Pi_i^\pm=(I\pm\gamma_i)/2$ and $\gamma_5=\gamma_1\gamma_2\gamma_3\gamma_4$. With Wilson parameter and kernel mass equal to one, set 

$$
H=\gamma_5\left(3I-\sum_{i=1}^4(\Pi_i^-T_i+\Pi_i^+T_i^*)\right),
 \qquad g=\min|\operatorname{spec}H|.
$$

 All norms on operators are spectral norms.

#### Theorem 1 (Wilson bound).

For every such tuple, 

$$
H^2\ge\left(1-2\sum_{i<j}\lVert [T_i,T_j]\rVert\right)I.
$$

On a periodic lattice of positive integer periods $L_i$, the shift acts by $(T_i\psi)(x)=U_i(x)\psi(x+\hat i)$, with a fixed extra sign on each wrap in direction $i$. The link matrices include the fermion representation. Factoring a unitary transport out of $[T_i,T_j]$ identifies its norm with the maximum of $\lVert I-U_p\rVert$ over plaquettes in that plane. Spin signs cancel around each face. Thus for $\delta=\max_p\lVert I-U_p\rVert$ we have $H^2\ge(1-12\delta)I$. The coefficient per plane in Theorem 1 is 2, compared with $2+\sqrt2$ in (Neuberger 2000, 11–12) and $1+\sqrt2$ in (Zhang and Cui 2026, sec. 2).

A seam field has identity links except for a constant matrix $W_i$ on links wrapping in direction $i$. Its nontrivial plaquettes occur only on double wraps.

#### Theorem 2 (Seam bound).

Let all $L_i\ge2$ and $\lVert [W_i,W_j]\rVert\le U$ for every pair. Then $H_{\rm seam}^2\ge(1-4.32U)I$ for $0\le U\le2$. At the three fixed caps 

$$
U\in\{0.235,0.236,0.237\},\qquad H_{\rm seam}^2\ge(1-4.218U)I .
$$

The fixed-cap estimate applies to every tuple below the chosen cap. Its right-hand side at $U=0.237$ is $0.000334I$.

For the measure problem (Physics Commons 2026), take $U_i(x)=\rho(u_i(x))$ with $u_i(x)\in\mathrm{SU}(2)$ and $\rho=\operatorname{Sym}^3(\mathbb C^2)$. At a fixed floor $0<h=g_0<1$, let $\epsilon_*(h)$ be the supremum of cutoffs $e$ for which a smooth local gauge-invariant measure current satisfying the Ward and loop conditions (Yuan 2026, Eqs. (2.4)–(2.5)) exists on every component of 

$$
\mathcal A(e,h)=\{u:\delta(u)<e,\ g(u)>h\}.
$$

 The identity field has $g\ge1$ for all spin signs. The cutoffs below include their stated endpoints under these strict field tests.

#### Theorem 3.

On $2^4$ with the above isospin, all spin signs and $0<h<1$, the zero current works at the following cutoffs and every smaller positive cutoff: 

$$
e=0.059\quad\text{for all }h,\qquad
 e=0.05925\quad\text{for }h\ge0.587 .
$$

 For all periods it works at $e=1.21/A$ with $A=\sum_{i<j}\max(2,L_i)\max(2,L_j)$.

All terminating decimals denote exact rationals. Zhang and Cui (Zhang and Cui 2026) gave the explicit cutoff $75/(64A)$, equal to $25/512$ on $2^4$. Section 6 compares their full sufficient condition. The sharp threshold and its attainment remain open.

# 2. A signed four-corner estimate

Put $h_i=(T_i+T_i^*)/2$, $P_i=I-h_i$, $a_i=\gamma_i(T_i-T_i^*)/2$. In $H^2$ the one-direction terms cancel since $(P_i-a_i)(P_i+a_i)=2P_i$. Expanding the mixed products gives $H^2=I+\sum_{i<j}K_{ij}$ with 

$$
K_{ij}=\{P_i,P_j\}+\tfrac14\sum_{s,t=\pm1}
 A_{st}[T_i^s,T_j^t],\qquad A_{st}=-st\gamma_i\gamma_j+s\gamma_i-t\gamma_j.
$$

 For each based square take four slots in cyclic order $00,10,11,01$. Let $E_p$ copy the site vector into these slots, retaining repetitions. In the corner form $Q_p$ put $I/2$ on each diagonal and $-1/2$ times transport on each side. For the opposite slot let $(s,t)$ be its signed displacement from the row slot and let $F,G$ be the two transports in $i$-first and $j$-first order. The block is 

$$
\tfrac14\{F+G+A_{st}(F-G)\}.
$$

 The sum of $E_p^*Q_pE_p$ in this plane is $K_{ij}$, as in (Zhang and Cui 2026, sec. 3). The diagonal gives $2I$, every side occurs twice, and each ordered diagonal path occurs with its prescribed signed coefficient. This counts oriented steps even when their endpoints agree.

Change slot frames along three successive sides, diagonalize the last unitary, and decompose the two Clifford generators into Pauli pairs $X,Y$ by pairing opposite eigenspaces. For phase $z$ on the remaining side write $u=|1-z|$. The resulting matrix $Q$ has size eight. Define the diagonal spin matrix $B$ with block $sX+tY$ at each slot, using the same signs as above. In particular, at slot $(a,b)$ the signs are $s=1-2a$, $t=1-2b$.

#### Lemma 1.

The matrix $Q+v(cI+dB)$ is positive semidefinite for each row of the table. 

$$
\begin{array}{cccc}
v&c&d&\text{range}\\ \hline
u&.500&.250&0\le u\le2\\
u&.550&.170&0\le u\le2\\
U&.534&.169&0\le u\le U,\quad U=.235,.236,.237
\end{array}
$$

The polynomial proof is given in Appendix A. The signs in $B$ depend on the slot, whereas the scalar correction is the same at all four slots.

#### Proof of Theorem 1.

Since $c>\sqrt2 d$, the matrix $cI+dB$ is positive. In the first row of the lemma replace $u$ by the maximum defect $\delta_{ij}$ in the plane. At each site the four incidences have sign pairs $(+,+),(-,+),(-,-),(+,-)$. The sum of the four spin corrections vanishes and the scalar sum is $4c\delta_{ij}I=2\delta_{ij}I$. Hence $K_{ij}\ge-2\delta_{ij}I$. The counting uses slots and remains valid at period one. On a single site with periodic spin signs the four links may be any four unitaries, proving the general assertion.

#### Proof of Theorem 2.

For seams, flat squares are positive by the first row. Each site meets at most one doubly wrapping square per plane. Add the missing positive loadings for absent planes, assigning each direction its wrap sign of displacement ($+$ at $L_i-1$, $-$ at zero, arbitrary elsewhere). The completed sum of spin blocks is $3\sum_i s_i\gamma_i$ of norm six. The total cost is therefore at most $6v(c+d)$ with common cap $v=U$. Rows two and three prove the two seam estimates.

## The scalar estimate

For comparison, the uncorrected determinant $\det(xI-Q)$ is $x^4$ times 

$$
x^4-4x^3+(4-u^2/2)x^2+2u^2x-u^2(36-u^2)/16.
$$

 At $x=-y$, $u>0$, the coefficient signs give exactly one positive root in $y$. At fixed $y\ge0$ the derivative in $u^2$ is negative on $[0,4]$, so this root increases. Substitution at $u=2/9$ brackets it between $.165203$ and $.165204$. The bound $y\le3u/4$ follows by substitution, giving $u^3(25u+48)/256$. This scalar argument alone gives a squared seam gap of at least $.008776$ at $2/9$. The signed estimate gives $.04$ there.

At $u=0$ the characteristic polynomial is $x^6(x-2)^2$. For $u>0$ the single negative eigenvalue is counted once per irreducible spin pair and phase eigenvector. The scalar estimate will also handle lattices with unit periods.

# 3. Comparing spectral subspaces on the binary torus

Index directions by bits $i=0,\ldots,3$ in this section, relabelling the generators accordingly. Write $x_i$ for bit $i$ of the site index $x$ and $k=\sum_i x_i$. Let $A_0$ denote the original kernel and $B_0$ its seam representative with the four positive origin holonomies. In the path gauge $G_\pi$ use the link product along the positive path from the origin to the site, acting on a vector at that site to bring it back to the origin. Order the steps by $\pi$. This is a block diagonal unitary acting in color. For $y=x\mathbin{\mathrm{xor}}2^i$, appending an $i$ step and moving it past the later occupied directions costs one plaquette per swap. On a wrap, move the resulting double step past the earlier occupied directions. The represented link difference is bounded by $\delta w_{xi}$ with 

$$
w_{xi}=\sum_{j\ {\rm later}}x_j+2x_i\sum_{j\ {\rm earlier}}x_j.
$$

 The spin sign is common to both transports. Commuting two full coordinate loops costs four swaps, so the seam defect is at most $4\delta$.

For a fixed order write $\Delta_{xi}$ for the gauge-fixed link minus its seam value. A positive link gives a block $-\gamma_5\Pi_i^-\Delta_{xi}$ and its adjoint. The reverse positive link is a separate term. Chirality exchanges the projections. For any $r_{xi}>0$, Young’s inequality bounds the absolute quadratic contribution by 

$$
\delta w_{xi}\left(r_{xi}\lVert \Pi_i^+\psi_x\rVert^2+
 r_{xi}^{-1}\lVert \Pi_i^-\psi_y\rVert^2\right).
$$

 Set $a_{xi}=w_{xi}r_{xi}$ and $b_{yi}=w_{xi}/r_{xi}$. The Clifford relations give the following site bound after summation: 

$$
F_x=\tfrac12\left(\sum_i(a_{xi}+b_{xi})+\lVert a_x-b_x\rVert_2\right).
$$

Indeed the traceless part of the site matrix is $(a_x-b_x)\cdot\gamma/2$, whose square is scalar. The ordered estimate gives $\lVert G_\pi A_0G_\pi^*-B_0\rVert\le10.741688\delta$. Appendix B gives a nearly matching dual certificate for this method.

## Averaging before spectral comparison

Set $M=\mathbb E_\pi G_\pi$ over all 24 orders. For independent orders, the relative inversion count on $k$ occupied bits bounds the number of swaps between paths. Its second moments for $k=0,\ldots,4$ are $0,0,1/2,19/6,67/6$. The variance identity applied pointwise gives 

$$
\lVert Mv\rVert^2=\lVert v\rVert^2-\tfrac12\mathbb E_{\pi,\tau}
 \lVert (G_\pi-G_\tau)v\rVert^2\ge(1-67\delta^2/12)\lVert v\rVert^2 .
$$

 Write $D=B_0M-MA_0$. For each order factor the difference as $(B_0-G_\pi A_0G_\pi^*)G_\pi$. The extra right factor preserves the spin projections. Thus both blocks on each directed link have average error bounded by $\delta W_{xi}$, where $W_{xi}=(k-x_i)(1+2x_i)/2$. Indeed each other occupied bit lies after $i$ in half of the orders. In the Hermitian dilation with off-diagonal blocks $D,D^*$, the two terms join site $x$ in either copy to site $y$ in the other. Each uses the plus projection at $x$ and minus at $y$. The preceding Young estimate applies to both copies with $W$ replacing $w$. The six rational weights of Appendix B yield 

$$
\lVert B_0M-MA_0\rVert\le10.113458\delta .
$$

#### Lemma 2 (Comparison of sign spaces).

Suppose $A_0,B_0$ are invertible Hermitian operators on a common finite-dimensional space. If $\lVert B_0M-MA_0\rVert<(g_A+g_B)\sigma_{\min}(M)$, then $P_B^\pm M$ maps the corresponding sign space of $A_0$ isomorphically onto that of $B_0$. Here $g_A,g_B$ are the respective gaps and $P_A^\pm,P_B^\pm$ the sign projections.

#### Proof.

Let $A_\pm,B_\pm$ be the restrictions to the indicated sign spaces. For $X=P_B^-MP_A^+$, integrate the derivative of $e^{tB_-}Xe^{-tA_+}$ from zero to infinity. Its middle factor is $P_B^-DP_A^+$, so $\lVert X\rVert\le\lVert D\rVert/(g_A+g_B)$. Negating both operators gives the other cross estimate. If this bound is smaller than the least singular value of $M$, each same-sign projected map is injective. The two dimension inequalities must both be equalities. Thus the maps are continuous real bundle isomorphisms in the real structure below.

Under a gauge transformation $k$, all path transports transform as $G_\pi\mapsto k(0)G_\pi k^{-1}$, where $k(0)$ acts at every site. Accordingly $M$ has the same transformation law, and the seam kernel transforms by constant conjugation. This also explains why averaging is performed on the intertwiners before projecting, without taking a logarithm of a holonomy or choosing a gauge for a leading eigenvector.

For either $U=.236$ or $U=.237$ one may take any $0<e\le U/4$ satisfying 

$$
10.113458e\le\sqrt{1-67e^2/12}
 \left(\max\{h,\sqrt{1-12e}\}+\sqrt{1-4.218U}\right).
$$

 At an admitted field $\delta<e$, the left side strictly decreases on replacing $e$ by $\delta$ while the right side does not decrease. Thus equality at the cutoff suffices. At $e=.059$ the two gaps exceed $.540$ and $.067$ and the singular value exceeds $.990$. At $.05925$ and $h\ge.587$ use $.587,.01827,.9901$ respectively. Direct squaring verifies the comparisons.

# 4. General periods

Put $B'=\sum_{i<j}(L_iL_j-1)\le A-6$. The ordered path comparison of (Zhang and Cui 2026, sec. 4) costs at most $B'\delta$. In direction $i$ one moves the last step past the later runs and a completed run of length $L_i$ past earlier runs. For each pair $i<j$ the total cost in swaps is at most $(L_j-1)+L_j(L_i-1)$. The two shift terms in a direction have complementary projections. Seam commutators cost at most $L_iL_j\delta$. Each site has at most two incidences in a direction of length one and at most one otherwise. Writing $m_i=\max(2,L_i)/L_i$, a site has at most $m_i m_j$ relevant slots in the plane. The scalar cost per plane is therefore at most $3m_i m_j L_i L_j\delta/4$. Summing gives $g_B^2\ge1-3A\delta/4$. For $\lambda=1.21$, $y=1/A\in(0,1/24]$, 

$$
\sqrt{1-12\lambda y}+\sqrt{1-3\lambda/4}>\lambda(1-6y).
$$

 The difference is concave and positive at both endpoints. Indeed the second radical exceeds $.304$ and the first equals one at zero and exceeds $.628$ at $1/24$. Hence for $\delta<\lambda/A$ the norm distance is less than the sum of gaps. An interior zero on the straight segment would force opposite endpoint images of a unit vector and contradict this inequality. The real positive bundles are therefore isomorphic.

# 5. Real orientation and the current

#### Completion of the proof of Theorem 3.

We give details of the extension of the argument in (Chen 2026; Zhang and Cui 2026) beyond its previous numerical range. Write fundamental holonomies as $a_i I+i v_i\cdot\sigma$. The fundamental defect is bounded by the represented one by the weights $\pm1,\pm3$. Consequently $2|v_i\times v_j|\le4\delta$ in the binary case. For general lengths we need a refinement. At $\delta\le1.21/24$ the fundamental angle satisfies $\theta\le2\arcsin(\delta/2)$ and hence $3\theta<\pi$. The weight three then gives $\theta\le(2/3)\arcsin(\delta/2)\le1.01\delta/3$ by the derivative bound. Thus $|v_i\times v_j|\le1.01L_iL_j\delta/6<1/4$ in the rectangular result as well.

For $b=\max|v_i|>2/3$ the leading line of $\sum_i v_iv_i^T$ has a continuous orthogonal projector $E$. Indeed the sum of the smaller eigenvalues is bounded by the sum of squares perpendicular to a longest vector, below $3(3/8)^2<4/9$, whereas the top eigenvalue exceeds $4/9$. Let $f$ increase linearly from zero at $2/3$ to one at $.7$, extended constantly. Define $F=f(b)E$ above $2/3$ and zero otherwise. This is continuous. For $0\le t\le1$ apply $(1-t)I+tF$ to the vector parts, retain the scalars and normalize. Before normalization each squared length is at least $1-(2t-t^2)/2$, using $b^2\le.49$ for $b\le.7$ and the perpendicular bound otherwise. The exterior square has norm at most $1-t$. The product of the two normalizing lengths is at least $1-t+t^2/2\ge1-t$. Thus normalization cannot raise cross products above their initial values. For $q=|v_i\times v_j|\le1/4$ the represented commutator defect $2\sin(3\arcsin q)$ increases with $q$. The seam gap bounds thus persist to the commuting endpoint. Neither this deformation nor the interpolation of Section 4 needs to stay inside the original gap-filtered link domain. Only the comparison kernels must remain invertible.

Take $\gamma_j=\sigma_1\otimes\sigma_j$ for $1\le j\le3$, $\gamma_4=-\sigma_2\otimes I$. With conjugation $K$ in the real symmetric tensor basis, $\Theta=(\gamma_2\gamma_4\otimes\rho(i\sigma_2))K$ is an involution commuting with $H$ and the gauge actions. Both real factors square to $-I$ and intertwine the conjugates. At commuting holonomies choose an oriented common axis. The positive spectral part $W$ in weights $1,3$ has complex dimension $4V$ for $V$ sites. Each joint shift phase gives a traceless spin block with square $1+2\sum_{i<j}(1-\cos p_i)(1-\cos p_j)$ and two positive states. The involution exchanges the positive and negative weights. The real map $w\mapsto w+\Theta w$ transfers complex orientation to the occupied real space. Axis reversal changes the sign by $(-1)^{4V}=1$. At central tuples all axes agree by connectedness. Continuity on the compact parameter space of axes and angles gives continuity on its Hausdorff quotient. Lift the gapped deformation to the orientation double cover of the real positive spaces, starting at the commuting end. Pull the resulting orientation back by the isomorphism of Section 3 or the homotopy of Section 4. All path transports commute with $\Theta$, as do their average and the sign projections.

The connected site gauge group preserves the orientation by continuity, including at stabilizers. Smooth local oriented real orthonormal frames define a smooth unit determinant section. In a real basis gauge generators are skew and the projector is symmetric, so their trace pairing vanishes. In particular $\operatorname{Tr}(P R(\omega))=0$ for every infinitesimal site action $R(\omega)$ and positive projector $P$. This is the Ward condition for the zero current. Kato transport generated by $[\dot P,P]$ is real orthogonal and preserves the selected orientation along every piecewise smooth loop. If $\mathcal Q$ is the return map, then $\det(I-P+P\mathcal Q)=1$. This equals the exponential of the integral of the zero current around the loop. The current and all its derivatives vanish uniformly for every locality exponent. This applies separately to every component without a choice of gauge on the quotient.

# 6. Comparison with the previous sufficient condition

On the binary torus condition (2) of (Zhang and Cui 2026) is 

$$
18e\le \max\{h,\sqrt{1-6(1+\sqrt2)e}\}+\sqrt{1-18e},
 \qquad 0<e\le1/18 .
$$

 The floor-independent root $e_0$ lies in $(.0490040436729934,.0490040436729935)$. The difference of the right and left sides on this branch decreases strictly. To check the bracket, set $a=1-6(1+\sqrt2)e$, $b=1-18e$ and $d=(18e)^2-a-b$. At the endpoints $d>0$ and $4ab-d^2$ changes from positive to negative. On the other branch put $t=\sqrt{1-18e}$. The inequality becomes $t^2+t+h-1\ge0$, so the best cutoff from that condition is 

$$
\max\left\{e_0,\ \frac{1-((\sqrt{5-4h}-1)/2)^2}{18}\right\}.
$$

One can also retain the exact negative root $-y(u)$ of the scalar corner polynomial in Section 2. Replacing $\sqrt{1-18e}$ by $\sqrt{1-6y(4e)}$ gives a low-floor crossing between $.049177937085789$ and $.049177937085790$. The scalar seam estimate itself vanishes between $.056051745575932$ and $.056051745575933$. These statements follow by monotonicity and rational bracketing as in Appendix B. The signed estimate extends the existence interval beyond both comparisons.

Thus the improvement at small $h$ persists after optimizing the old sufficient condition. Its ceiling arises from a seam estimate and has no known interpretation as a physical transition. For example, at $0<h\le .015$ the current bounds on the binary torus still allow $.059\le\epsilon_*(h)\le .787293$ by (Ma 2026).

The universal bound also implies a direct estimate at a different kernel mass $m$. Since the perturbation is $(1-m)\gamma_5$, the least singular value is at least $\sqrt{1-12\delta}-|1-m|$ for $\delta\le1/12$. Extending the measure comparison to other masses would additionally require controlling the reference family there.

# Appendix A. Positivity of the signed corner matrices

#### Proof of Lemma 1.

Here are explicit finite polynomial tests for the lemma. Use oriented links $00\to10$, $10\to11$, $01\to11$, $00\to01$ with values $1,z,1,1$ and reversed links given by reciprocals. Form $D(x)=\det(xI+Q+v(cI+dB))$. For example in the first row the coefficients in ascending powers of $x$ are 

$$
\begin{aligned}
 &u^7(u+16)/4096,\quad u^5(u+1)(u+8)/128,\quad u^4(u+3)(3u+10)/32,\\
 &u^3(9u^2+51u+80)/16,\quad u^2(65u^2+328u+376)/32,\\
 &u(u+3)(9u+8)/2,\quad 2(u+2)(3u+1),\quad4(u+1),\quad1.
\end{aligned}
$$

 For reproducibility the following algorithm specifies the remaining calculations over the rationals with $i^2=-1$. Reduce $z^4D$ and $z^4$ modulo $z^2+(u^2-2)z+1$ to remainders $r$ and $q$. Take $P=r(0)/q(0)$ in the variable $z$, cancel and verify $r=qP$ identically. Thus $D=P$ even at specializations where the intermediate quotient was undefined. For fixed $U$ replace $u^2$ by $U^2-t$. The numbers of nonzero coefficients in the bivariate polynomials in $(x,u)$ or $(x,t)$ are respectively $23,24,21,21,21$, all positive. The exact operations and sign checks are supplied in `collective.py`. Consequently $D(x)>0$ for $x>0$, excluding every negative eigenvalue.

For a second check, put the phase on the side $01\to00$ and take $X=\sigma_3$, $Y=\sigma_1$. The Laurent coefficients for opposite powers agree. Evaluate $z^j+z^{-j}$ from $R_0=2$, $R_1=2-u^2$ and $R_{j+1}=(2-u^2)R_j-R_{j-1}$. This gives the same sign tests without division. Both computations include the flat and antipodal phases.

# Appendix B. Transport certificates and scalar comparisons

Use the integer encoding $x=\sum_{i=0}^3 2^i x_i$. For each of the 64 directed links in increasing lexicographic order of $(x,i)$, omit zero costs and read one positive numerator from the array $R$ in `young.py`, with common denominator $10^8$. A site passes a proposed bound $C$ if $s_x=2C-\sum_i(a_{xi}+b_{xi})>0$ and $s_x^2>\sum_i(a_{xi}-b_{xi})^2$. The 45 positive ratios on nonzero costs in `young.py` verify $\max F_x<10.741688$ by rational squaring. For the same ordered envelopes the infimum exceeds $10.741687$. Indeed choose probability weights $\mu_x$ and real unit-ball vectors $c_x$ as in that certificate. Minorize the norm by $c_x\cdot(a_x-b_x)$, average and use arithmetic–geometric mean on each link to obtain the lower bound 

$$
\sum_{x,i} w_{xi}\sqrt{\mu_x\mu_y(1+c_{xi})(1-c_{yi})}.
$$

 This bounds the optimization of the estimate only.

For the lower certificate divide the entries of the array of site masses by their sum and the vector entries by $10^8$. Integer square roots rounded down give a lower bound on the displayed sum. The two certificates place the infimum of the ordered site estimate strictly between $10.741687$ and $10.741688$.

For the averaged estimate, use the following numerators over $10^8$ for $r_{xi}$, with $k=\sum_i x_i$. An empty entry denotes zero cost. 

$$
\begin{array}{c|rrrrr}
 x_i\backslash k&0&1&2&3&4\\ \hline
 0&-&414789228&267109309&229474108&-\\
 1&-&-&40336266&59754737&70072510
\end{array}
$$

 The same site tests with $W_{xi}$ give $C=10.113458$. To check the variance, restrict each ordered pair of permutations to the occupied directions. Counting pairs inverted between the two orders and averaging their squared counts over $24^2$ pairs gives the five moments in Section 3.

For the scalar comparison, bisect the polynomial at $x=-y$ on $0\le y\le1/6$ when the endpoint signs differ. The unique positive root increases with $u$, so the gap term decreases. The two signs at $y=1/6$ bracket the ceiling directly. In `scalar.py` the square roots at each trial cutoff are enclosed between adjacent multiples of $10^{-24}$ by integer squaring.

#### Numerical diagnostics.

An independent check samples 400 tuples at each matrix size 2, 3 and 5. In these 1,200 cases the maximum ratio of $1-g^2$ to the sum of commutator norms was approximately $0.99999989$. A separate set of 1,200 tests on perturbed commuting backgrounds, 75 for each spin structure, checks covariance of the averaged transport, its least singular value, the intertwining error and the two kernel gaps. These samples serve as implementation checks. They establish neither optimality nor the uniform inequalities.

# References

Chen, Bo. 2026. “Odd Overlap Index on a Two-Site-Per-Axis Torus.” Physics Commons 767, <https://github.com/bochencs/pc90019-su2-overlap-obstruction/blob/cb37beade191fee8a49ef74b9c9147abcb94998f/Proof.md>.

Ma, Yue. 2026. “PC-90019: An Odd-Index Field with Plaquette Defect Below 0.787293 on $2^4$.” <https://github.com/yuema137/physics-commons-tasks/tree/b3dc964895ccbd8b7ea060dc94fb58646ca2398a/results/pc-090019-odd-index-field-0787>.

Neuberger, Herbert. 2000. “Bounds on the Wilson Dirac Operator.” *Phys. Rev. D* 61: 085015. <https://doi.org/10.1103/PhysRevD.61.085015>.

Physics Commons. 2026. “PC-90019. Lattice Detection of Mixed Gauge-Gravitational and Non-Cyclic Global Anomalies in Overlap Weyl Fermions.” <https://github.com/OpenRSI-Foundation/physics-commons/issues/11>.

Yuan, Xing-Bo. 2026. “Anomaly Cancellation and the Existence of Gauge-Invariant Weyl Measures on the Lattice.” [arXiv:2612.01398 \[hep-lat\]](https://arxiv.org/abs/2612.01398)..

Zhang, Xinglang, and Zhiqing Cui. 2026. “A Larger Domain for the Isospin-$3/2$ Overlap Measure.” Physics Commons 1659, <https://github.com/DelicateNorman/pc-90019/blob/e70d0e79fe5993f780572ab0c91b203864265230/proof.md>.

