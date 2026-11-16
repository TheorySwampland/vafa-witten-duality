# Horizontal spectral operator

Date: 2026-11-15. Status: exact finite resolvent equation and formal classical-factorization mechanism, awaiting independent review. A closed spectral curve and the final Mochizuki residue are not evaluated here.

## Canonical determinant

Use [the exact finite fermion determinant](horizontal-fermion-determinant.md). Let \(N,L\) be cutoffs, \(k=N+L\), \(t=M/h\), and \(A=2a\). On indices \(0\le i,j<k\), set

\[
G_{ij}=q^i d_i\frac{(t)_{i+1}(1-t)_j}
{i!j!(i-j+t)},\qquad
\frac{d_i}{d_{i-1}}
=r(i-N),\quad
r(v)=\frac{(A-hv)^2-M^2}{A-hv}.
\tag{1}
\]

The horizontal baseline truncated to an \(N\times L\) rectangle is

\[
Z_{N,L}=
\frac{[y^N]\det(I+yG)}
{q^{N(N-1)/2}\prod_{i=0}^{N-1}d_i}.
\tag{2}
\]

For each fixed instanton degree, sufficiently large finite cutoffs give the exact untruncated coefficient. All matrix equations below are finite-dimensional identities. Integral \(t\) is understood using the polynomial convolution form of the kernel before specialization.

Write \(X=\operatorname{diag}(0,1,\ldots,k-1)\) and

\[
u_i=q^i d_i\frac{(t)_{i+1}}{i!},
\qquad v_j=\frac{(1-t)_j}{j!}.
\]

The kernel satisfies the rank-one displacement equation

\[
[X,G]+tG=uv^{\mathsf T}.
\tag{3}
\]

## Exact resolvent loop equation

Let

\[
B=(I+yG)^{-1},\qquad R=GB,
\qquad f=Bu,\qquad g^{\mathsf T}=v^{\mathsf T}B.
\]

Then

\[
\boxed{[X,R]+tR-ytR^2=fg^{\mathsf T}.}
\tag{4}
\]

Indeed \([X,R]=B[X,G]B\), while \(BGB=R-yR^2\). Substituting (3) proves (4). In terms of the occupation matrix \(K=yR\), the same identity is

\[
[X,K]+tK-tK^2=yfg^{\mathsf T}.
\tag{5}
\]

This is an exact nonlinear resolvent relation, with an explicitly known rank-one source. It retains the shifted Cauchy denominator and does not replace it by an ordinary orthogonal-polynomial kernel.

If \(\mathcal D(y,q)=\det(I+yG)\) and \(\theta_y=y\partial_y\), taking the trace gives

\[
\boxed{t\,\theta_y^2\log\mathcal D
=y\,v^{\mathsf T}(I+yG)^{-2}u.}
\tag{6}
\]

The physical trace is canonical, not grand canonical. Therefore its \(q\)-response is

\[
q\partial_q\log Z_{N,L}
=-\frac{N(N-1)}2+
\frac{[y^N]\{\mathcal D\,\operatorname{Tr}(XK)\}}
{[y^N]\mathcal D}.
\tag{7}
\]

One cannot apply (6) after simply replacing \(\mathcal D\) by \([y^N]\mathcal D\); coefficient extraction and the logarithm do not commute.

## Rational shift equation

The one-particle factors are not arbitrary. For interior indices \(0\le i,j<k-1\), (1) gives

\[
\boxed{
G_{i+1,j+1}
=\mathcal A(i)\,G_{ij}\,\mathcal B(j),
}
\tag{8}
\]

where

\[
\mathcal A(i)=q\,r(i+1-N)\frac{i+1+t}{i+1},
\qquad
\mathcal B(j)=\frac{j+1-t}{j+1}.
\]

Equations (3) and (8), together with the finite boundary rows, are a concrete discrete linear-system problem. Clearing the denominators produces polynomial coefficients. They determine the actual content deformation that a Ward calculation must retain.

Equivalently, the Cauchy determinant expansion has one-body weight

\[
\omega_i=q^id_i\frac{(1+t)_i(1-t)_i}{(i!)^2}
\]

and pair interaction \((i-j)^2/((i-j)^2-t^2)\). Its exact Pearson ratio is

\[
\boxed{
\frac{\omega_{i+1}}{\omega_i}
=q\,r(i+1-N)\frac{(i+1)^2-t^2}{(i+1)^2}.
}
\tag{9}
\]

The ratio has numerator degree four and denominator degree three after substituting \(r\). Thus this is not the undeformed NO thermal state. Assigning a familiar Painlevé equation solely from the existence of a Cauchy kernel would require an additional proof.

## Formal classical factorization from geometric regularity

The coefficientwise regularity proof in [the horizontal-regularity note](horizontal-regularity.md) extends to additional characteristic-class probes. For an auxiliary fundamental mass \(v\), insert

\[
\left(\frac{e(\mathcal V\otimes\mathbb C_v)}{v^{\operatorname{rk}\mathcal V}}\right)^u.
\tag{10}
\]

The power is defined formally by its logarithm and binomial expansion in Chern classes. At any fixed coefficient of \(q\), properness bounds the relevant cohomological degrees. With several probes, work first over formal series in all their exponents \(u_i\) and inverse masses \(v_i^{-1}\).

The compact extension and exceptional-shift argument apply to these multiplicative characteristic classes. Every probe has total mass degree zero after the normalization in (10). Shifting its line bundle by the exceptional divisor shifts its mass at the two new vertices. Consequently the same proof makes every coefficient of

\[
xz\log Z(\mathbf u;\mathbf v)
\]

regular in \((x,z)\), coefficientwise in \(q,\mathbf u\) and the inverse probe masses. Higher odd polar terms are first made independent of every mass by the exceptional shifts; their positive remaining weight degree excludes them exactly as before. The proof requires no positivity or analytic probability measure.

On the self-dual line, define the active-color occupation logarithm

\[
C_\lambda(v)=\sum_{\square\in\lambda}\log(v-c_\square),
\qquad c_\square=h(i-j).
\]

The vacuum-normalized probe uses \(C_\lambda(v)-|\lambda|\log v\); the omitted size term is handled by a rescaling of \(q\). Differentiating the probed free energy shows that every connected cumulant of a fixed number of \(C\)-insertions is \(O(h^{-2})\), coefficientwise in the instanton variable and inverse spectral parameters.

Now define the standard self-dual rational profile

\[
Y_\lambda(v)=v\prod_{\square\in\lambda}
\frac{(v-c_\square-h)(v-c_\square+h)}
{(v-c_\square)^2}.
\tag{11}
\]

Its logarithmic insertion is the central finite difference

\[
\log\frac{Y_\lambda(v)}v
=C_\lambda(v-h)+C_\lambda(v+h)-2C_\lambda(v).
\tag{12}
\]

Apply this finite-difference operator to each argument of a connected cumulant. Every application begins with \(h^2\partial_v^2\). Therefore

\[
\boxed{
\left\langle
\prod_{j=1}^s\log\frac{Y_\lambda(v_j)}{v_j}
\right\rangle^{\rm conn}
=O(h^{2s-2}).
}
\tag{13}
\]

The expectation in (13) is the *content-deformed* baseline (14) of the regularity note, normalized by its partition function. This is a formal large-mass/small-equivariant statement. It is not a claim of convergence uniform in the spectral variables.

Consequently its classical profile \(\mathcal Y(v)\), defined by the leading logarithmic mean, has the factorization property

\[
\lim_{h\to0}^{\rm formal}
\left\langle\prod_j
\left(\frac{Y_\lambda(v_j)}{v_j}\right)^{e_j}
\right\rangle
=\prod_j\left(\frac{\mathcal Y(v_j)}{v_j}\right)^{e_j}
\tag{14}
\]

for finitely many integer exponents \(e_j\). This supplies the factorization needed in a classical Ward calculation without pretending that the content-deformed measure is the original oscillator Gaussian state. It does not evaluate \(\mathcal Y\).

The cross-Ext convention in [the hook-response calculation](horizontal-hook-response.md) uses the opposite content. Its profile is therefore \(Y_{\rm cross}(v)=-Y_\lambda(-v)\). Equations (13)–(14) apply to that profile after the same reflection of every spectral variable. The content-deformed mean is not generally odd, so this reflection must not be replaced by an undeformed-NO symmetry.

## Remaining spectral problem

The unresolved task is to combine the canonical coefficient extraction in (2), the rational shift (8), and the connected classical limit (13) into an evaluated profile or period. Equations (4)–(9) give actual finite operator constraints; (13) removes a separate factorization assumption. They do not yet identify a finite-genus algebraic curve.

In particular, multiplying the two vertex symbols as if their positive and negative Fourier expansions lived in one common annulus is invalid. Such a manipulation replaces the vertex by a fractional shift and loses the charge and normal-ordering information that (2) retains. Likewise, the factorial one-body growth at generic fixed \(h\) prevents using the naive infinite determinant as an analytic substitute for this coefficientwise construction.
