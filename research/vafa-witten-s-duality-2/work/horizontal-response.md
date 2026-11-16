# Horizontal marked-response state

Date: 2026-11-15. Status: exact formal response reductions and an evaluated first normal period in terms of the actual background profile, awaiting independent review. The rank-two horizontal formula on general surfaces is not proved.

## Current state

* [Compact regularity](horizontal-regularity.md) proves weak Nekrasov regularity for the simultaneous adjoint and fundamental model. The physical adjoint mass is \(M=1\); the printed shifted-mass convention is not used literally.
* [The residue target](horizontal-residue-target.md) reduces the simple-type calculation to four baseline functions and two normal combinations, with a paired Seiberg–Witten residue. Derivatives are taken before substituting the instanton variable \(Q/s\).
* [The hook response](horizontal-hook-response.md) evaluates the complete first normal prepotential derivative as one background-profile primitive and one marked algebraic-root period. It includes the unrestricted background, not only a fixed partition.
* [The marked vertex](horizontal-marked-vertex.md) packages the required second normal/shape combination into exact creation currents and a genuine regular derivative. [The two-jet formula](horizontal-double-response.md) and [Frobenius kernel](horizontal-frobenius-kernel.md) retain every Durfee-two term and connected subtraction.
* The remaining problem is the content-deformed background profile and its relevant shape/covariance jets, followed by the actual paired Mochizuki residue. The finite fermion determinant and Pearson resolvent in [the spectral-operator note](horizontal-spectral-operator.md) are formal identities; they do not evaluate that profile by themselves.

## Minimal response directions

Write the local expansion in the physical convention as

\[
xz\log Z=F_0+(x+z)H+(x+z)^2G_1+xzG_2+O_{\rm hom}(3).
\]

On the mass slice \(a=m=s\), let

\[
f(s)=F_0(s,s,1),\qquad h_{\rm diag}(s)=H(s,s,1),
\]

\[
g(s)=F_{0,m}(s,s,1),\qquad
\mathscr R(s)=F_{0,mm}(s,s,1)+2H_m(s,s,1).
\tag{1}
\]

The source's simple-type pairing needs \(f,h_{\rm diag},G_1,G_2\), together with \(g'\) and \(\mathscr R\), rather than seven unrelated local series. The exact six-factor expression and its prefactors are in the residue-target note. In particular, one must retain complementary basic classes or the full SW sum: a termwise raw-summand identification with a single theta monomial is not the target.

Use fixed framing \(a\), put

\[
A=2a,\quad \delta=m-a,\quad x=h,\quad z=-h+\eta.
\]

Then the two genuinely normal quantities are extracted by

\[
g=-\operatorname{CT}_{h=0}h^2\partial_\delta\log Z\big|_{\delta=\eta=0},
\]

\[
\boxed{
\mathscr R=-\operatorname{CT}_{h=0}h^2
\bigl(\partial_\delta^2+2\partial_\delta\partial_\eta\bigr)
\log Z\big|_{\delta=\eta=0}.
}
\tag{2}
\]

The \(h^{-3}F_{0,m}\) term in the mixed derivative does not contribute to the Laurent constant in (2). Holding \(a\) fixed is essential: then the cross-color framing is constant, and the fundamental mass of the second color is \(A+\delta\).

At \(\delta=0\), the first box kills every nonempty first-color partition for every \(\eta\). Therefore all pure shape derivatives of the baseline remain one-partition responses. The second marked combination in (2), however, includes both one and two Frobenius pairs.

## Actual baseline and first normal period

The self-dual baseline is

\[
Z_{\rm base}
=\sum_\mu Q^{|\mu|}
\prod_{H\in H(\mu)}\left(1-\frac{M^2}{h^2H^2}\right)
\prod_{(i,j)\in\mu}
\frac{(A+h(i-j))^2-M^2}{A+h(i-j)}.
\tag{3}
\]

Let \(\mathcal Y(v;A,M,Q)\) denote its normalized classical transition profile in the cross-Ext convention of [the hook response](horizontal-hook-response.md), equation (16). The spectral reflection between the source and cross conventions is retained; the content potential is not invariant under transposition.

Set

\[
\Phi(v;Q)=\frac{\mathcal Y(v-M;Q)\mathcal Y(v+M;Q)}{\mathcal Y(v;Q)^2},
\]

and define the marked cusp root by

\[
\xi(w;Q)+w(\xi(w;Q)^2-M^2)\Phi(A+\xi(w;Q);Q)=0,
\qquad \xi(0;Q)=0.
\tag{4}
\]

The full first normal derivative is the formal identity

\[
\boxed{
g(a,M;q)=
\left[
\int_A^\infty\log\frac{\mathcal Y(v;Q)}v\,dv
+\int_0^w\xi(t;Q)\frac{dt}{t}
\right]_{A=2a,\ w=Q=q}.
}
\tag{5}
\]

The first primitive is in the probe variable, with the background parameters fixed. The second primitive varies only the released-color variable \(w\). The two instanton variables are identified afterward.

The second term may also be written as a marked dilogarithm residue, with the corresponding contour and sign convention:

\[
\int_0^w\xi(t;Q)\frac{dt}{t}
=\operatorname{Res}_{z=0}\operatorname{Li}_2\left(
w\frac{M^2-z^2}{z}\Phi(A+z;Q)\right).
\tag{6}
\]

Lagrange inversion proves (6). The hook response proves (5) by the exact all-hook generating operator and opposite-parameter WKB transport, followed by the geometric factorization of profile probes in the actual background. Thus (5) removes an independent marked sum, while leaving the background spectral problem visible.

## Complete marked creation state

Let \(P_\lambda\) be the first-color fundamental factor and \(N^\eta\) the dimensionful Ext polynomial in the marked-vertex convention. Row reversal gives

\[
P_\lambda(\delta,\eta)
=N^\eta_{\lambda\varnothing}(\delta-\eta).
\]

After transporting the Jack metric to the fixed Hall space, the entire state is

\[
\boxed{
|K(\delta,\eta)\rangle
=\exp\left[-\frac{\delta}{h\sqrt{1-\eta/h}}C\right]|0\rangle,
\qquad C=\sum_{n>0}\frac{\alpha_{-n}}n.
}
\tag{7}
\]

In particular,

\[
\bigl(\partial_\delta^2+2\partial_\delta\partial_\eta\bigr)|K\rangle\big|_0
=h^{-2}(C^2-C)|0\rangle.
\]

The regular covector contains the full adjoint self factors, both shifted cross masses, and the second-color fundamental factor. Its shape derivative is genuine and is not set to zero by (7). The exact pairing and connected subtraction are [marked-vertex equations (7)–(11)](horizontal-marked-vertex.md). Its only released-vacuum Jack correction is explicitly evaluated in equations (12)–(14), so no unspecified connection matrix element remains.

## Analytic boundary

[The local divergence theorem](horizontal-divergence.md) proves factorial coefficient growth at regular physical-mass-one parameters and an exact Borel radius. Consequently neither (3) nor its fermion determinant may be treated as an ordinarily convergent local \(q\)-series at arbitrary fixed equivariant parameters.

The identities in this note are coefficientwise formal, or concern explicitly identified small-equivariant jets. Fixed-background hook jets have a separate bound proved in [the hook-scalar note](horizontal-hook-scalar.md); that bound is not an unrestricted-background convergence theorem. A future evaluation or bound must apply to the actual free-energy jets or to the compact paired residue. The previously completed adjoint-only theta and Gaussian formulas cannot be substituted for this content-deformed state.
