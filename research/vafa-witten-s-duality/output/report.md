# S-duality normalization and initial research result

Research date: 2026-11-15. The entry and authoritative problem have been read in full. The initial exploration found a normalization discrepancy that changes the answer to the stated problem. The calculations below have not received independent review.

**Under the literal displayed nontrivial-Brauer definition in the prescribed reference, with the standard normalized SU and untwisted sectors, the transformation is false already on a quartic K3 in rank two. With the missing vacuum factor restored, this counterexample disappears and the general proposition remains unresolved.** Owner has been asked which convention governs further research; no convention change has been applied to the authoritative input.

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

## Concrete counterexample under the literal reading

Choose a very general smooth quartic K3 with \(\operatorname{Pic}(X)=\mathbb ZH\), \(H^2=4\), and take \(r=2\), \(c_1=0\). These data obey every geometric hypothesis. Write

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

## Corrected formulation

For the conventionally normalized conjecture, replace the nontrivial-Brauer identification by

\[
\mathsf{VW}_{X,w}(q)=q^{-\chi(\mathcal O_X)/(2r)+rK_X^2/24}
Z^{PGL_r,Eu}_{X,w}(q).
\]

Make the remaining normalization explicit as well: if \(o(w)=0\) and \(\xi\) is an algebraic lift, set \(\mathsf{VW}_{X,w}=r\mathsf{VW}^{SU(r)}_{X,\xi}\) in Jiang–Kool's convention. Keep the Fourier sum and the transformation in the original problem unchanged. This repair agrees with the K3 formulas; it has not been proved here for general surfaces.

## Progress on the corrected question

The [universal-function note](../work/universal-formula.md) derives an explicit free-function parametrization of the proven rank-three symmetry and blow-up relations. In that note's notation,

\[
u=q^{-1/8}\left(1+\frac94q+q^2h(q)\right),\qquad h(q)\in\mathbb Q[[q]],
\]

remains arbitrary under those relations alone. This freedom affects the zero-determinant vertical branch on an allowed quintic surface. It can preserve any finite coefficient check and can have zero convergence radius. This establishes a limitation of those relations, not divergence of the actual geometric invariants.

On the same quintic, the relations do determine the vertical branches with determinant residues \(H\) and \(2H\) as explicit meromorphic eta/theta expressions. The missing horizontal contribution and the full twisted-sector S-transformation remain separate requirements.

The [obstruction note](../work/obstruction.md) records why torsion, polarization choice, and genericity do not provide the anticipated geometric counterexample. It also derives a smaller exact target for a proof: with \(A=\operatorname{NS}(X)/r\subset V=H^2(X,\mu_r)\), the specified algebraic electric classes control \(r^{\rho}\) sums over cosets of \(A^\perp\), rather than all \(r^{b_2}\) individual flux functions. The cited recent polarization-independence theorem is recorded with its source-version caveat.

## Next decision

If the literal displayed reference definition governs, the K3 calculation supplies the negative answer, subject to independent review. If the standard vacuum-normalized theory governs, preserve this normalization correction and continue the general research. The most concrete next input is a closed determination or a new functional equation for the free rank-three series, together with geometric control of the twisted aggregate sums. Neither a formal substitution of \(-1/\tau\) nor additional finite coefficient checks would settle those requirements.
