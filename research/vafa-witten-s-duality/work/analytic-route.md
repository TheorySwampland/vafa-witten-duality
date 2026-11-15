# Analytic convergence route

Date: 2026-11-15. Status: archived exploratory byproduct, not independently reviewed. Owner has selected the literal statement, disproved by the [K3 counterexample](k3-flux.md), as this unit's scope; that result awaits independent review. This note concerns the corrected conventionally normalized theory and is retained for a possible future unit, with no active continuation here.

## Result

A recent convergence theorem gives strong control of each generic four-dimensional adjoint Nekrasov series. It does not directly prove convergence of the Vafa–Witten series obtained by a nonequivariant toric specialization. There is a concrete obstruction to a tempting Cauchy-contour argument: already for rank two on the toric test surface \(\mathbb P^2\), the coefficient of \(q^n\) has a genuine pole at

\[
m+n\epsilon_1+\epsilon_2=0.
\]

Along \((\epsilon_1,\epsilon_2,m)=(s,bs,1)\), with \(b\notin\mathbb R\), these poles approach the nonequivariant point \(s=0\). Thus there is no fixed disk on which every coefficient is holomorphic. This does not imply divergence of the specialized Vafa–Witten series. It identifies an additional residue estimate needed to derive convergence by this method.

## Available analytic theorem

[Le Floch, arXiv:2602.19425v2](https://arxiv.org/html/2602.19425v2), Theorem 1.1 and §3.1, treats the four-dimensional adjoint-matter instanton sum. For non-real \(\epsilon_1/\epsilon_2\), with Coulomb differences away from \(\epsilon_1\mathbb Z+\epsilon_2\mathbb Z\), its proof gives a bound of the form

\[
|Z_{\boldsymbol\lambda}|\leq
\exp\!\bigl(C\sqrt{|\boldsymbol\lambda|}\log(2+|\boldsymbol\lambda|)\bigr).
\]

The constant depends on the parameters and their distances from the pole lattice. This gives absolute convergence for \(|q|<1\). The explicit estimates in equations (3.3)–(3.10) make the bound uniform on compact parameter families with uniformly positive lattice separation. The lower-bound argument needs no assumption preventing zeros in the numerator.

The older [Felder–Müller-Lennert paper](https://arxiv.org/html/1709.05232), Theorem 5, concerns a restricted K-theoretic parameter region and pure/fundamental matter; adjoint matter receives an extension sketch in §3.2. Its region includes

\[
|q_i|\max_\alpha|u_\alpha|<\min_\alpha|u_\alpha|.
\]

This fails near \(q_i=1\) for fixed \(|y|\ne1\) and \(u_\alpha=y^{-\alpha}\). Moreover, the three \(\mathbb P^2\) toric charts cannot all have both coordinate characters of modulus less than one. That theorem therefore supplies no direct route to the required specialization.

## Geometric specialization

The [supplied Arbesfeld–Kool–Laarakker source](../input/arxiv-2602.07898v1/source/VWfromInstantonArXiV.tex), equation `adjSeries`, lines 459–461, identifies its framed-sheaf series with the K-theoretic adjoint-matter Nekrasov function. Proposition `prop:main`, lines 486–496, specializes each chart by

\[
t_j\mapsto(w_\alpha)_j,\qquad e_i\mapsto L_i^{(\alpha)}y^{-i},
\]

multiplies over the toric charts, and finally sets \(t_1=t_2=1\). The detailed comparison is equation `Gfromchi`, lines 1192–1194. The proof at lines 1186–1187 explicitly allows mixed denominators

\[
1-y^k t_1^{v_1}t_2^{v_2}.
\]

The introduction at line 496 and Remark `propmainstrong` at lines 1200–1207 also say that the complete product is coefficientwise Laurent polynomial in \(t_1,t_2\). The calculation below shows that this stronger wording cannot be used literally for the displayed framed product. Regular specialization at \(t_1=t_2=1\), as required by the geometric construction, is a weaker statement and survives the example.

For the cohomological limit, write

\[
t_j=e^{\beta\epsilon_j},\qquad y=e^{\beta m},\qquad
e_i=e^{-\beta a_i},
\]

and let \(\beta\to0\) coefficientwise. With \(L_i=\mathcal O\), the source specialization gives \(a_i=im\). The symmetrization factor tends to one. A tangent weight \(W=e^{\beta E}\) contributes

\[
\frac{1-y/W}{1-1/W}\longrightarrow\frac{E-m}{E}.
\]

This is the adjoint Nekrasov factor, in a convention compatible with the formulas below. Taking this limit coefficientwise is legitimate for the rational expressions; taking it through the infinite \(q\)-sum requires additional analytic control.

## One-box calculation

Take \(r=2\), \(L_0=L_1=\mathcal O\), and toric test surface \(S=\mathbb P^2\). The auxiliary surface need not satisfy \(p_g>0\): it is used to determine universal functions, as allowed in §2 of the supplied paper.

At instanton number one, only the color with framing character \(y^{-1}\) survives the specialization \(e=(1,y^{-1})\). Its tangent characters are

\[
t_1,\quad t_2,\quad y^{-1},\quad yt_1t_2.
\]

The other color has a tangent character \(y\), making its numerator zero. The surviving contribution is

\[
Z_1(t_1,t_2,y)=\frac{1+y}{y}
\frac{(t_1-y)(t_2-y)(t_1t_2-1)}
{(t_1-1)(t_2-1)(yt_1t_2-1)}.
\]

The coefficient of \(q\) in the complete toric product is the sum of this expression over

\[
(t_1,t_2),\quad(t_1^{-1},t_2/t_1),\quad(t_1/t_2,t_2^{-1}).
\]

The divisor \(yt_1t_2=1\) is a generic pole of the first summand and neither other summand has that divisor. Its numerator does not vanish identically there. Consequently the sum is not a Laurent polynomial in \(t_1,t_2\).

Equivalently, its cohomological local contribution is

\[
z_1(x,z,m)=\frac{2(x-m)(z-m)(x+z)}{xz(x+z+m)}.
\]

Summing over the three charts yields

\[
f_1(x,z,m)=
\frac{6(6m^3+2mx^2-2mxz+2mz^2+2x^3-3x^2z-3xz^2+2z^3)}
{(-m+2x-z)(m+x-2z)(m+x+z)}.
\]

It is regular at \((x,z)=(0,0)\), with value \(-36\), but it has a genuine mixed pole. In particular,

\[
\left.(m+x+z)f_1(x,z,m)\right|_{z=-x-m}
=-\frac{2m(x-m)(x+2m)}{x(x+m)}\ne0.
\]

The rational simplification and this residue numerator were computed with `uv run --with sympy python`. They also follow directly by substitution in the three chart terms.

## Pole approaching the limit

The one-box obstruction extends to every instanton number. Use the partition formula from Le Floch's equation (2.1), with Coulomb parameters \((a_0,a_1)=(0,m)\). For a box \((i,j)\in\lambda\), let \(\ell_\mu(i,j)=\mu'_j-i\) and \(A_\lambda(i,j)=\lambda_i-j\). The two factors for colors \(I,J\) have denominators

\[
d=a_I-a_J-x\ell_\mu+z(A_\lambda+1),\qquad
d'=a_I-a_J-x(\ell_\mu+1)+zA_\lambda,
\]

and numerators \(d-m\), \(d'+m\), respectively.

For a tuple with total size \(k\), the coefficients of \((x,z)\) in \(d\) lie in

\[
1-k\leq -\ell_\mu\leq k,\qquad 1\leq A_\lambda+1\leq k,
\]

and those in \(d'\) lie in

\[
-k\leq-\ell_\mu-1\leq k-1,\qquad0\leq A_\lambda\leq k-1.
\]

Consider the divisor \(m+nx+z=0\), with total size at most \(n\). In the first toric chart the only possible denominator with this divisor is \(d\) with \(a_I-a_J=m\), \(-\ell_\mu=n\), and \(A_\lambda=0\). These equalities force

\[
\lambda=(1^n),\qquad\mu=\varnothing,
\]

and the box is \((n,1)\). Thus exactly one rank-two tuple at instanton number \(n\) has the pole: the empty color-zero partition and the column of \(n\) boxes in color one. Its numerator and every other denominator are generically nonzero on the divisor, so the pole is simple with nonzero residue.

The other toric charts cannot contribute that pole at total size at most \(n\). For the second chart \((-x,z-x)\), a denominator \(m+u(-x)+v(z-x)\) would require \((u,v)=(-n-1,1)\), outside the bounds above; a denominator with \(-m\) would require \(v=-1\). For the third chart \((x-z,-z)\), the corresponding possibilities require either \(v=-n-1\) or \(v=n+1\), also outside the bounds. Denominators independent of \(m\) cannot contain this divisor.

In the coefficient of \(q^n\) of the product of chart series, the unique singular term therefore places all \(n\) boxes in the first chart and none in the other charts. There is no cancellation. Along \(x=s\), \(z=bs\), \(m=1\), the coefficient has a pole at

\[
s_n=-\frac1{n+b}\longrightarrow0.
\]

Each fixed coefficient is still regular at \(s=0\). The pole sequence proves that coefficientwise regularity cannot be strengthened to holomorphy of every coefficient on one fixed neighborhood.

## Archived future-unit estimate

The generic estimate is still useful on a fixed contour. Set \(\epsilon=(s,bs)\), with \(b\notin\mathbb R\), and keep \(m\ne0\) fixed. Every toric chart changes the pair of equivariant parameters by an integral unimodular matrix, so its lattice is the same \(s(\mathbb Z+b\mathbb Z)\). Framing differences differ from integer multiples of \(m\) by lattice elements. A radius \(\delta>0\) can be chosen so that \(|s|=\delta\) misses every relevant resonance. On this compact circle there is a positive uniform lattice separation, and Le Floch's explicit estimates bound the complete toric \(q^n\)-coefficient by \(\exp(O(\sqrt n\log n))\).

Let \(f_n(s)\) be that coefficient. The correct residue formula is

\[
f_n(0)=\frac1{2\pi i}\oint_{|s|=\delta}\frac{f_n(s)}s\,ds
-\sum_{0<|p|<\delta}\operatorname{Res}_{s=p}\frac{f_n(s)}s.
\]

The boundary term has the required subexponential estimate. The second term cannot be omitted: the preceding pole family gives explicit interior poles for arbitrarily large \(n\). A bound \(\bigl|\sum_p\operatorname{Res}(f_n/s)\bigr|\leq C_0C_1^n\) would suffice for a positive cusp-convergence radius; a subexponential bound would give radius at least one. Neither estimate has been established here. Factorization formulas for Nekrasov residues are a concrete tool for a possible future unit to investigate.

Even a positive convergence theorem for all vertical universal functions would address only one part of the corrected proposition in a future unit. It would not give the horizontal contribution, all twisted aggregate sectors, analytic continuation throughout the upper half-plane, or the exact S-transformation.
