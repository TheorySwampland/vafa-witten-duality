# Rank-three Szegő comparison

Date: 2026-11-15. Status: exact cross-Szegő shift, critical-symbol determinant and prime-form evaluation, awaiting independent review. The complete physical contour has not yet been identified with the final expression below.

## Result

The scalar Szegő factor has a useful two-parameter shift identity: its change under simultaneous spectral translation by three is an explicit cross-ratio Jacobian plus two symmetric Wiener–Hopf boundary terms. Separately, the balanced prime-form product of the rank-three critical divisor evaluates exactly to the curvature of the degree-three elliptic map.

In Tate coordinates, this prime-form product gives a concrete form of the remaining target:

\[
\boxed{
e^{R_3(q)}\stackrel{?}{=}
\frac{\sqrt{A(q)}}{P(q^3)^4}
\frac{\mathscr E_{
\rm crit}(a(q))}{X_+(q)}.
}
\tag{1}
\]

Every factor on the right is evaluated below. Thus a determinant proof must produce the critical-divisor energy, one critical coordinate and the displayed normalization. Merely replacing a logarithmic symbol by its zero divisor would omit terms.

## Cross-Szegő spectral shift

Put \(Q=q^3\), \(T(z)=3D_z\log\theta_Q(z)\), and use the plus-sign convention

\[
F_\kappa(z)=\kappa+T(z),\qquad
f_\kappa(z)=\log F_\kappa(z)=\sum_{n\in\mathbb Z}f_{\kappa,n}z^n.
\]

The logarithm has the large-\(\kappa\) branch on the auxiliary annulus of the profile calculation. Let \(z_\kappa\) be the canonical zero of \(F_\kappa\). In the notation of [the profile Ward equation](profile-ward-equation.md), \(z_\kappa=z_*(-\kappa)\). Define

\[
B(\kappa,\lambda)=\sum_{n>0}n f_{\kappa,n}f_{\lambda,-n},\qquad
f_{\kappa,-}=\sum_{n<0}f_{\kappa,n}z^n.
\]

The bilinear form is symmetric on these particular symbols. Indeed, its antisymmetric part is a constant term of \((D f_\kappa)f_\lambda\), which is a derivative of a function of the common variable \(T(z)\).

The exact shift identity is

\[
\boxed{
\begin{aligned}
B(\kappa+3,\lambda+3)-B(\kappa,\lambda)
={}&f_{\kappa,-}(z_\lambda)+f_{\lambda,-}(z_\kappa)
-f_{\kappa,-}(1)-f_{\lambda,-}(1)\\
&+\log\frac{3(z_\kappa-z_\lambda)}
{(\kappa-\lambda)(1-z_\kappa)(1-z_\lambda)}.
\end{aligned}
}
\tag{2}
\]

All quantities are initially analytic germs on domains where the zero and pole separated by the auxiliary contour are simple. The coincident-parameter limit is taken after cancellation. The logarithm is fixed by continuation from the same cusp germ.

To derive (2), use \(F_{\kappa+3}(Qz)=F_\kappa(z)\). Shifting the contour for the logarithmic derivative crosses the canonical zero \(z_\kappa\) and the theta pole at one. For every nonzero integer \(n\),

\[
\boxed{
Q^n f_{\kappa+3,n}
=f_{\kappa,n}+\frac{z_\kappa^{-n}-1}{n}.
}
\tag{3}
\]

Substitution in the definition of \(B\) yields two linear sums in the Wiener–Hopf coefficients and one elementary logarithmic sum. At the pole one uses

\[
\lim_{z\to1}\bigl(f_\kappa(z)+\log(1-z)\bigr)=\log(-3).
\]

At the other canonical zero, \(F_\kappa(z_\lambda)=\kappa-\lambda\). These two evaluations combine the positive Fourier parts and the apparent \(\log(1-1)\) term into the cross-ratio in (2).

For \(\lambda=\kappa\), equation (2) becomes

\[
B(\kappa+3,\kappa+3)-B(\kappa,\kappa)
=2\bigl(f_{\kappa,-}(z_\kappa)-f_{\kappa,-}(1)\bigr)
-\log\frac{-(1-z_\kappa)^2T'(z_\kappa)}3.
\tag{4}
\]

The negative Wiener–Hopf terms in (2) or (4) are genuine. They must be combined with the thermal covariance, not discarded as part of a zero-divisor replacement. In particular, (2) is stronger than a self-Szegő identity when two color-edge insertions are paired.

## The critical elliptic symbol

Use the degree-three function from the profile Ward note:

\[
F(w)=w\frac{\theta_Q(qw)^3}{\theta_Q(w)^3},\qquad
L(w)=D_w\log F(w)=1+T(qw)-T(w).
\tag{5}
\]

It satisfies

\[
L(Qw)=L(w),\quad L(q^2/w)=L(w),\quad
L(w)+L(qw)+L(q^2w)=0.
\tag{6}
\]

The last equation follows directly by telescoping and \(T(Qw)=T(w)-3\). The two poles of \(L\) on the elliptic curve are \([1]\) and \([q^2]\). Let \(a=a(q)\) be its canonical zero with \(a(0)=-1/2\); its other zero is \(b=q^2/a\), modulo \(Q^\mathbb Z\).

On the annulus \(1<|w|<|q|^{-1}\), it is convenient to use the representative \(1/(qa)\) for the second zero. The exact factorization is

\[
\boxed{
L(w)=C(q,a)
\frac{\theta_Q(a/w)\theta_Q(qaw)}
{\theta_Q(1/w)\theta_Q(qw)},
\qquad
C(q,a)=-\frac{3P(Q)^2\theta_Q(q)}
{\theta_Q(a)\theta_Q(qa)}.
}
\tag{7}
\]

The divisor and ellipticity determine the ratio up to a constant. At \(w=1\), the residue of \(L\) is \(-3\), while \(\theta'_Q(1)=-P(Q)^2\); these fix the constant displayed in (7).

Write \(\log L=\ell_0+\sum_{n\ne0}\ell_nw^n\) in this chamber. The theta products give

\[
\ell_0=\log C,
\qquad
\boxed{
\ell_{-n}=\frac{(1-a^n)(1-q^{2n}/a^n)}{n(1-q^{3n})},
\qquad \ell_n=q^n\ell_{-n},\quad n>0.
}
\tag{8}
\]

Thus the ordinary strong-Szegő constant of this critical symbol is explicitly

\[
\boxed{
E(L)=\exp\sum_{n>0}
\frac{q^n(1-a^n)^2(1-q^{2n}/a^n)^2}
{n(1-q^{3n})^2}.
}
\tag{9}
\]

Equivalently, put \(r=(1,q^2,a,q^2/a)\), \(\varepsilon=(1,1,-1,-1)\), and \((z;Q,Q)_\infty=\prod_{i,j\ge0}(1-zQ^{i+j})\). Then

\[
E(L)=\prod_{i,j=1}^4
(qr_ir_j;Q,Q)_\infty^{-\varepsilon_i\varepsilon_j}.
\tag{10}
\]

These products converge normally for small \(|q|\). The determinant interpretation is the standard scalar Szegő factor, equivalently the determinant of the Toeplitz multiplicative defect. The analytic/formal Fredholm formulation is given in [Borodin–Okounkov, arXiv:math/9907165](https://arxiv.org/abs/math/9907165), with a direct operator proof in [Basor–Widom, arXiv:math/9909010](https://arxiv.org/abs/math/9909010).

Equations (9)–(10) evaluate an actual determinant; they do not identify it with \(e^{R_3}\). In particular the double product contains more information than the finite divisor pairing evaluated next.

## Balanced prime-form product

Normalize the multiplicative prime form by

\[
\mathsf E(z,w)=\frac{\theta_Q(z/w)}{\sqrt{z/w}\,P(Q)^2}.
\]

A consistent local choice of the square roots gives \(\mathsf E(w,z)=-\mathsf E(z,w)\). For the critical divisor \([a]+[b]-[1]-[c]\), with \(b=q^2/a\) and \(c=q^2\), define its ordered off-diagonal pairing

\[
\mathscr E_{\rm crit}(a)
=\frac{\mathsf E(a,b)\mathsf E(1,c)}
{\mathsf E(a,1)\mathsf E(a,c)\mathsf E(b,1)\mathsf E(b,c)}.
\tag{11}
\]

Theta inversion and quasi-periodicity reduce all six prime forms to

\[
\boxed{
\mathscr E_{\rm crit}(a)
=\frac{aP(Q)^4\theta_Q(q)\theta_Q(qa^2)}
{\theta_Q(a)^2\theta_Q(qa)^2}
=\frac{aL'(a)}3
=\frac{D_w^2\log F(a)}3.
}
\tag{12}
\]

For the middle equality, differentiate (7) at its simple zero \(w=a\). The factor \(\theta_Q(a/w)\) contributes \(P(Q)^2/a\); using \(\theta_Q(1/a)=-a^{-1}\theta_Q(a)\) gives (12). Thus the prime-form pairing is exactly a critical curvature. It changes sign when the two zeros are exchanged, according to the chosen ordering of (11); its square is independent of that ordering.

## Tate-coordinate evaluation

Use \(t=\theta_Q(q)\) and the exact cubic from the Ward note:

\[
X=w\frac{\theta_Q(qw)\theta_Q(q^2w)}{\theta_Q(w)^2},\quad
Y=-F(w),\quad
Y^2+AXY+qY=X^3,\quad A^3=t^{12}+27q.
\]

Comparison at the pole \(w=1\) fixes the invariant differential:

\[
D_wX=-\frac{P(Q)^2}{t}(2Y+AX+q),\qquad
D_wY=-\frac{P(Q)^2}{t}(3X^2-AY).
\tag{13}
\]

At the canonical nontrivial critical point \(a\), \(3X_+^2=AY_+\). Differentiating \(L=D_wY/Y\) there gives

\[
D_wL(a)=\frac{6P(Q)^4}{t^2}
\frac{X_+(2Y_++AX_++q)}{Y_+}.
\]

The critical quadratic and \(A^3=t^{12}+27q\) simplify this to

\[
\boxed{
\mathscr E_{\rm crit}(a)
=-\frac29P(Q)^4t^4\sqrt A,
\qquad \sqrt A(0)=1.
}
\tag{14}
\]

The sign follows from \(a(0)=-1/2\), where the curvature is negative. This normalization uses the cusp branch, not a finite instanton comparison.

The desired evaluation recorded in the Ward note is \(e^{-R_3}=-9X_+/(2At^4)\). Equation (14) makes this algebraically equivalent to (1). In logarithmic form the remaining matching is

\[
R_3\stackrel{?}{=}
\log\frac{\mathscr E_{\rm crit}(a)}{X_+}
+\frac12\log A-4\log P(Q),
\tag{15}
\]

whose right side has zero constant term with the prescribed combined branch.

## Remaining matching

The new identities determine the spectral-translation anomaly, the critical-symbol Szegő determinant, and the off-diagonal critical-divisor prime-form product. They do not yet prove that all same-edge, distinct-edge, dispersion and diagonal terms in the completed physical contour equal (15).

In particular, the self-contact terms and the Wiener–Hopf boundary terms in (2) have to be combined before a contour is shrunk onto the critical divisor. Once the thermal covariance cancels the latter boundary terms, (12)–(15) identify the precise curvature, critical-coordinate and modular normalization factors that the remaining calculation must produce. No rank-three quadratic or meromorphic-continuation claim is made here.
