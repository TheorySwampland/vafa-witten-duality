# Counterexample to the literal S-duality proposition

Research date: 2026-11-15. **Result: counterexample to the literal proposition. Review status: awaiting independent review.**

**The literal proposition is false:** a very general quartic K3 surface, rank two, and \(c_1=0\) violate its S-transformation under the literal §5.2 definition of the nontrivial-Brauer sectors, with the prescribed standard SU and untwisted sectors. Restoring the vacuum factor \(q^{a_X}\) removes this counterexample.

Owner has decided that the literal statement governs this unit. This resolves the earlier normalization question and makes the counterexample the unit's result. The Atlas statement will be corrected separately, and the corrected proposition is reserved for a new unit. The authoritative input remains unchanged. The argument below and its supporting calculation await independent review.

## Normalization discrepancy

Let

\[
v(r,\xi,n)=2rn-(r-1)\xi^2-(r^2-1)\chi(\mathcal O_X),
\qquad
a_X=-\frac{\chi(\mathcal O_X)}{2r}+\frac{rK_X^2}{24}.
\]

The [prescribed van Bree–Gholampour–Jiang–Kool source](../input/arxiv-2308.02288v2/source/main.tex), lines 901–908, defines its virtual Euler series as

\[
Z^{PGL_r,Eu}_{X,w}(q)=\sum_n q^{v(r,\xi,n)/(2r)}e^{\mathrm{vir}}(M_{Y,\xi/r}(r,\xi,n)).
\]

Its §5.2, lines 1425–1428, identifies the nontrivial-Brauer sector with this series. However, the cited [Jiang–Kool construction](../input/arxiv-2006.10368v2/source/main.tex), equation `evirgenfun`, includes the factor \(q^{a_X}\). Thus the literal §5.2 sector is \(q^{-a_X}\) times the normalized one. On K3 this is \(q^{1/r}\).

The problem simultaneously prescribes the exact §5.2 conventions and calls this series normalized. Restoring the factor is a mathematical correction, not a harmless change of notation. The source comparison and complete K3 calculation are in [the K3 note](../work/k3-flux.md).

## Counterexample

Choose a very general smooth quartic K3 with \(\operatorname{Pic}(X)=\mathbb ZH\), \(H^2=4\), and polarization \(H\). Take \(r=2\), \(c_1=0\). Here \(H_1(X,\mathbb Z)=0\), \(p_g(X)=1\), \(\chi(\mathcal O_X)=2\), and \(e(X)=24\), so these data obey every geometric hypothesis. The K3 formula includes the required generalized semistable invariants. Write

\[
D_2=\Delta(2\tau)^{-1},\qquad
D_0=\Delta(\tau/2)^{-1},\qquad
D_1=\Delta((\tau+1)/2)^{-1}.
\]

The established K3 formulas give the SU function

\[
U_0=\frac18D_2+\frac14(D_0+D_1).
\]

The standard untwisted flux sum and the sum of normalized nontrivial-Brauer sectors are respectively

\[
A=\frac14D_2+D_0+D_1,
\qquad
N=(2^{21}-1)D_0+(2^{10}-1)D_1.
\]

The conventional PSU function is \(A+N\), whereas the literal §5.2 identification produces \(A+q^{1/2}N\). At \(\tau=i\), the discriminant transformation gives \(D_2(i)=2^{12}D_0(i)\). Consequently

\[
U_0(i)-2^{-12}\bigl(A(i)+e^{-\pi}N(i)\bigr)
=2^{-12}(1-e^{-\pi})N(i)>0.
\]

The strict positivity follows from the nonzero, nonnegative Hilbert-scheme Euler coefficients in the nontrivial K3 sectors. The target requires this difference to vanish. Its sign and branch conventions introduce no ambiguity here: \(\chi=2\), \(e=24\), and \(2\tau/i=2\).

All series in this example converge near the cusp and are holomorphic on the upper half-plane. The failed clause is the S-transformation itself. The argument is analytic and exact; the numerical illustration in the K3 note is not needed for the proof.

## Effect of restoring the vacuum factor

Restoring the vacuum factor changes the nontrivial-Brauer identification to

\[
\mathsf{VW}_{X,w}(q)=q^{-\chi(\mathcal O_X)/(2r)+rK_X^2/24}
Z^{PGL_r,Eu}_{X,w}(q).
\]

On the rank-two K3 example, \(a_X=-1/2\). This replaces \(A+q^{1/2}N\) by \(A+N\) and restores the established K3 S-transformation. The untwisted convention used throughout is \(\mathsf{VW}_{X,w}=r\mathsf{VW}^{SU(r)}_{X,\xi}\) for an algebraic lift \(\xi\) when \(o(w)=0\). Thus restoring \(q^{a_X}\) removes this counterexample while keeping the Fourier sum and weight factor unchanged. It does not establish the corrected proposition on general surfaces.

## Archived exploratory result

The following three sections preserve work completed before Owner selected the literal statement. These byproducts are not further tasks for this unit. Any investigation of the corrected proposition belongs to the later, separate unit; all deductions retained here remain awaiting independent review.

The [universal-function note](../work/universal-formula.md) derives an explicit free-function parametrization of the proven rank-three symmetry and blow-up relations. In that note's notation,

\[
u=q^{-1/8}\left(1+\frac94q+q^2h(q)\right),\qquad h(q)\in\mathbb Q[[q]],
\]

remains arbitrary under those relations alone. This freedom affects the zero-determinant vertical branch on an allowed quintic surface. It can preserve any finite coefficient check and can have zero convergence radius. This establishes a limitation of those relations, not divergence of the actual geometric invariants.

On the same quintic, the relations do determine the vertical branches with determinant residues \(H\) and \(2H\) as explicit meromorphic eta/theta expressions. The missing horizontal contribution and the full twisted-sector S-transformation remain separate requirements.

The continuation [isolates the missing rank-three datum geometrically](../work/rank-three-route.md). Let \(\mathcal Z\) be the local framed-sheaf series with framing \((1,y^{-1},y^{-2})\), and let

\[
J=\left.\frac{\mathcal Z(q;x,z/x,y)\mathcal Z(q;x/z,z,y)}{\mathcal Z(q;x,z,y)}\right|_{x=z=1,\;y\to1},
\]

where the equivariant specialization precedes the cohomological limit. The toric comparison proves \(J=\overline B^{-1}\). The missing conjectural evaluation is exactly

\[
J^2-SJ+\frac{qW^3}{4S}=0,
\qquad
S=q^{1/8}\frac{\Theta_{A_2,0}}{\eta^3},\quad
W=q^{-5/24}\frac{\Theta_{A_2,1}}{\eta^3},\quad J(0)=1.
\]

The current blow-up theorem determines a sum of two exceptional-flux terms; this equation determines their product. Framing and Serre-duality symmetries do not provide that additional equation. Complementary SW basic classes make every determinant's full vertical sum symmetric in the two branches. Consequently only the scalar product \(p=uv\), rather than globally meromorphic individual roots, is needed. Proving the displayed equation would settle the rank-three vertical analytic formula on every allowed surface, while leaving the other contributions required for S-duality.

The [obstruction note](../work/obstruction.md) records why torsion, polarization choice, and genericity do not provide the anticipated geometric counterexample. It also derives a smaller exact target for a proof: with \(A=\operatorname{NS}(X)/r\subset V=H^2(X,\mu_r)\), the specified algebraic electric classes control \(r^{\rho}\) sums over cosets of \(A^\perp\), rather than all \(r^{b_2}\) individual flux functions. The cited recent polarization-independence theorem is recorded with its source-version caveat.

## Geometric comparison

The [twisted aggregate continuation](../work/twisted-aggregate-route.md) proves that a flux admits some ample coprime polarization exactly when \(w\notin A^\perp\). All nontrivial-Brauer fluxes failing that test lie in the single zero Fourier coset. Their sum contributes identically to every algebraic electric sector.

More substantially, the note derives a finite-coefficient PGL–SL comparison without coprimality. Start at a prime-rank nontrivial-Brauer fiber and fix finitely many normalized Chern characters. Integrality and Bogomolov's inequality bound the possible equal-slope splitting classes. Uniform negativity of the nearby primitive Hodge subspaces reduces these to a finite set of lattice vectors. None is algebraic at the starting fiber, so a small neighborhood excludes every such slope wall. Relative proper moduli and virtual-cycle compatibility then permit comparison with a nearby Brauer-trivial fiber, where slope stability makes the untwisting agree with ordinary Gieseker stability.

This deduction requires the source's local or dense Noether–Lefschetz hypothesis. The source establishes the required density for smooth degree-\(d\ge4\) hypersurfaces in \(\mathbb P^3\), giving a geometric comparison for every nontrivial-Brauer flux on those surfaces. The comparison fiber may depend on the finite truncation. The result supplies neither closed invariant values nor a single fiber for the infinite series, and it does not resolve the generalized zero-flux sector. The detailed argument is unreviewed.

## Analytic limit

The [analytic convergence note](../work/analytic-route.md) investigates a recent generic convergence theorem for adjoint Nekrasov sums. Its direct transfer through the nonequivariant limit fails for a concrete reason: already on the rank-two toric \(\mathbb P^2\) test product, the coefficient of \(q^n\) has a genuine pole at

\[
m+n\epsilon_1+\epsilon_2=0.
\]

Under \((\epsilon_1,\epsilon_2,m)=(s,bs,1)\), these poles approach \(s=0\). Each coefficient is regular at the limit, but no common pole-free disk exists for all coefficients. The generic convergence theorem controls a fixed outer contour; extracting the value at zero also requires the enclosed residues. An exponential bound on their total would suffice for positive cusp-convergence radius. Such a bound remains unproved. This calculation rejects that direct convergence argument; it does not show divergence of the geometric VW series.

## Unit conclusion

The rank-two quartic K3 calculation is a counterexample to the literal proposition governing this unit. The failure is caused by the missing vacuum factor in the referenced nontrivial-Brauer definition; its restoration removes the exhibited failure. **The unit's result is recorded as awaiting independent review.** The research task is concluded on this literal basis. Correction of the Atlas statement and research on the corrected proposition are reserved for a separate unit, as Owner directed.
