# Quartic commutator mode kernel

Date: 2026-11-15. Status: exact mode and contact formula, awaiting independent review. The dressed two-transfer trace is not evaluated here.

## Result

The degree-\(L\) part of \([\Omega,C]\), with \(C=\sum_{L>0}\alpha_{-L}/L\), has an explicit rational coefficient for every genuine two-particle move. The one-particle contact contribution has an additional Dirac-sea boundary term. It is

\[
\boxed{
c_\lambda(p,L)=
\sum_{\substack{k\in M(\lambda)\\k\ne p,p+L}}
\gamma_L(k-p)-\frac1{2L},
}
\tag{1}
\]

for a legal move \(p\to p+L\), where

\[
\boxed{
\gamma_L(t)=\frac1{2t(t-L)}
+\frac{\operatorname{sgn}(t)-\operatorname{sgn}(t-L)}{2L^2},
\qquad t\ne0,L.
}
\tag{2}
\]

The matrix element is \(c_\lambda(p,L)\) times the usual fermionic sign of that one-particle move. Omitting the boundary term gives an incorrect vacuum-to-one-box matrix element.

## Antisymmetric two-body kernel

For ordered distinct pairs \(q_1>q_2\) and \(p_1>p_2\), write

\[
Q(q;p)=\psi_{q_1}\psi_{q_2}\psi_{p_2}^*\psi_{p_1}^*.
\]

If \(q_1+q_2=p_1+p_2\), put

\[
d_q=q_1-q_2,\qquad d_p=p_1-p_2,
\]

\[
\omega(q;p)=
\frac{2\min(d_q,d_p)}{d_p^2-d_q^2}
\quad(d_q\ne d_p).
\tag{3}
\]

Set \(\omega=0\) for unequal total energy, coincident entries within a pair, or identical ordered pairs. Extend antisymmetrically in each pair to arbitrary ordered arguments.

Formula (3) is exactly the coefficient of \(Q(q;p)\) in \(\Omega\). For an outward move, \(d_q=d_p+2n\), it becomes
\(-\frac12(1/n-1/(n+d_p))\), agreeing with [the Jack connection](jack-connection.md). The reverse move has the opposite coefficient.

For disjoint source and target sets with total energy difference

\[
L=q_1+q_2-p_1-p_2>0,
\]

the coefficient in \([\Omega,C]\) is

\[
\boxed{
\begin{aligned}
f_L(q;p)=\frac1L\Big[
&\omega(q_1,q_2;p_1+L,p_2)
+\omega(q_1,q_2;p_1,p_2+L)\\
&-\omega(q_1-L,q_2;p_1,p_2)
-\omega(q_1,q_2-L;p_1,p_2)
\Big].
\end{aligned}
}
\tag{4}
\]

The antisymmetric convention automatically supplies signs when a shifted endpoint crosses its partner. Invalid coincident pairs contribute zero.

To prove (4), use

\[
[\alpha_{-L},\psi_i]=\psi_{i+L},\qquad
[\alpha_{-L},\psi_i^*]=-\psi_{i-L}^*.
\]

Commuting the bilinear current through the quartic operator shifts one of its four indices. Reindexing the resulting four sums gives (4). Thus no six-fermion insertion occurs.

Since every nonzero \(\omega\) has magnitude at most \(1/2\),

\[
|f_L(q;p)|\le \frac2L.
\tag{5}
\]

This bound is uniform in all four endpoints. It controls the operator coefficient, not the Ext dressing.

## Contact coefficient

For a one-particle move \(p\to p+L\), take a spectator \(k\ne p,p+L\). The quartic monomial with this shared occupied mode is

\[
\psi_{p+L}\psi_k\psi_k^*\psi_p^*
=n_k\,\psi_{p+L}\psi_p^*.
\]

Translate \(p\) to zero and put \(t=k-p\). Two of the four terms in (4) vanish because they are diagonal two-body kernels. The remaining terms are

\[
\omega(L,t;0,t+L)=\frac{|t|-L}{2Lt},
\]

\[
\omega(L,t-L;0,t)=
\frac{|t-L|-L}{2L(t-L)}.
\]

Their difference divided by \(L\) is (2).

This gives the interior spectator coefficient, but collecting an infinite Dirac sea before taking the commutator loses a boundary term. The original grouped quartic expression for \(\Omega\) is locally finite on each energy state; its four separately reindexed terms need not be.

## Finite-cutoff derivation

First restrict every original fermion index in \(\Omega\) and \(\alpha_{-L}\) to \([-N,N]\), and take their commutator there. For a fixed finite-energy state, the original operators stabilize as \(N\) increases.

Away from the lower boundary the contact coefficient is (2). For the bottom \(L\) occupied modes, \(k=-N,\ldots,-N+L-1\), the term involving the index \(k-L\) is absent. Each such mode therefore has an additional contribution tending to \(-1/(2L^2)\). The upper boundary is unoccupied and contributes nothing. Taking the cutoff to infinity yields exactly \(-1/(2L)\), proving (1).

The boundary correction as an operator is

\[
-\sum_{L>0}\frac{\alpha_{-L}}{2L}=-\frac12 C.
\tag{6}
\]

It must be retained in the exact commutator identity. In the final outer dressed Laurent constant it is proportional to the already evaluated first-ribbon trace, which has zero Laurent constant; that later simplification does not justify omitting it before the contact calculation.

For example, a vacuum ribbon of length \(L\), with source \(p=-a\), \(1\le a\le L\), has contact coefficient

\[
c_\varnothing(-a,L)
=\frac{2a-1-L}{2L^2}
+\frac{H_{L-a}-H_{a-1}}{2L},
\tag{7}
\]

where \(H_0=0\). It vanishes for \(L=1\), as required. At \(L=2\), the coefficients are \(1/8\) and \(-1/8\); after the ribbon height signs, both Schur matrix elements are \(1/8\). Vacuum contacts must therefore not be set to zero at arbitrary degree.

## Profile form of the contact

Let \(h\) be the ribbon height, equal to the number of occupied Maya positions strictly between \(p\) and \(p+L\). Put

\[
A(t)=P_{L,\lambda}(t-p),
\qquad a_1=\frac{A''(0)}{2A'(0)}.
\]

The finite endpoint product implies

\[
\sum_{\substack{k\in M(\lambda)\\k\ne p}}
\left(\frac1{k-p}-\frac1{k-p-L}\right)
=a_1-\frac1L.
\]

Its cutoff-dependent vacuum terms tend to zero. Combining with (1)–(2) gives

\[
\boxed{
c_\lambda(p,L)
=-\frac{A''(0)}{4L A'(0)}
+\frac{h+1/2}{L^2}-\frac1{2L}.
}
\tag{8}
\]

Thus, relative to the first-ribbon current coefficient \(1/L\), the exact contact insertion is

\[
Lc_\lambda(p,L)
=-\frac{A''(0)}{4A'(0)}
+\frac{h+1/2}{L}-\frac12.
\]

It consists of a derivative of the rational ribbon profile, a finite interval-occupation statistic, and the boundary constant. The interval statistic has the finite Fourier kernel \(\sum_{t=1}^{L-1}z^t\); it is not an unspecified dependence on the background.

There is also a uniform coefficient bound. Outside \(0<t<L\), \(\gamma_L(t)\) is positive; inside it is negative. Summing its absolute values gives

\[
\sum_{t\in\mathbb Z\setminus\{0,L\}}|\gamma_L(t)|
=\frac{2H_L-1}{L}.
\]

Therefore

\[
\boxed{
|c_\lambda(p,L)|\le\frac{2H_L-\tfrac12}{L}.
}
\tag{9}
\]

The estimate is independent of the partition and both endpoints. It does not bound the corresponding dressed partition sum by itself.

## Fourier interpretation

The grouped connection has the explicit logarithmic two-variable Fourier kernel in the Jack note. The commutator multiplies its four-fermion field by

\[
\sum_{L>0}\frac{q^{bL}}L
(z_1^{-L}+z_2^{-L}-z_3^{-L}-z_4^{-L}),
\]

with the overall sign reversed for \([\Omega,C]\) versus \([C,\Omega]\). On fixed nonzero field contours this is a normally convergent sum of four logarithms for sufficiently small \(q\).

Equations (4) and (8), with the boundary correction (6), give the exact mode interpretation of that field expression. A dressed contour calculation must preserve either the grouped connection prescription or these explicit normal-ordered contacts. The remaining difficulty is the Ext-ratio dressing and the compatible zero-energy contour chambers, not the commutator's support or its mode coefficients.
