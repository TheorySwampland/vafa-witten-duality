# Horizontal matter Ward equation

Date: 2026-11-15. Status: new coefficientwise residue-pairing theorem and a closed formal profile recursion, awaiting independent review. No fixed-degree conformal theorem or undeformed NO theta curve is assumed. Analytic continuation of the resulting profile and the final surface residue remain separate questions.

## Closed formal equation

Use physical adjoint mass \(M\ne0\), framing weights \((-a,a)\), fundamental mass \(m=a\), and \(A=2a\). The active-color profile in [the spectral-operator note](horizontal-spectral-operator.md) is

\[
Y_\mu(v)=v\prod_{s\in\mu}
\frac{(v-c_s-h)(v-c_s+h)}{(v-c_s)^2},\qquad
c_s=h(i-j).
\]

Its classical normalized profile \(\mathcal Y(v)\) obeys the exact coefficientwise equation

\[
\boxed{
\mathcal Y(v)=v-q\operatorname{PP}_{v=0}
\left[
r_A(v)\frac{\mathcal Y(v-M)\mathcal Y(v+M)}{\mathcal Y(v)}
\right],\qquad
r_A(v)=\frac{(A+v)^2-M^2}{A+v}.
}
\tag{1}
\]

Here \(\operatorname{PP}_{v=0}\) retains strictly negative powers of \(v\), coefficient by coefficient in \(q\). Shifted profiles are expanded near \(v=0\), not at infinity. The coefficients satisfy

\[
\mathcal Y(v)=v+\sum_{n\ge1}q^nY_n(v),\qquad
Y_n(v)\in v^{-1}\mathbb C[v^{-1}],
\tag{2}
\]

over the field of rational functions in generic masses. Equation (1) uniquely determines every \(Y_n\), because its right-hand side at order \(q^n\) involves only \(Y_0,\ldots,Y_{n-1}\).

The profile whose roots have the opposite content convention is

\[
\mathcal Y_{\rm cross}(v)=-\mathcal Y(-v).
\]

It obeys the same equation with \(r_A(v)\) replaced by \(((A-v)^2-M^2)/(A-v)\). No oddness of the content-deformed profile is assumed, and no sign change of \(q\) is made.

## Growing-degree character

The finite-parameter statement works more generally. Put \(\epsilon=\epsilon_1+\epsilon_2\),

\[
\mathbf S(z)=\frac{(z+\epsilon_1)(z+\epsilon_2)}{z(z+\epsilon)},
\quad
\sigma_s=M(i-j)+\epsilon(1-j),
\quad
H_\nu=\prod_{s\in\nu}\mathbf S(Mh_s+\epsilon a_s).
\]

Let \(Y_{\rm tot}(x)\) be the ordinary rank-\(r\) gauge profile, and let \(P(x)\) be a polynomial of degree \(f\) inserted as the fundamental added-box factor. Define the unnormalized auxiliary character

\[
\boxed{
X_P(x)=\sum_\nu q^{|\nu|}H_\nu
\prod_{s\in\nu}P(x+\sigma_s)
\frac{\prod_{t\in\partial_+\nu}Y_{\rm tot}(x+\sigma_t+\epsilon)}
{\prod_{t\in\partial_-\nu}Y_{\rm tot}(x+\sigma_t)}.
}
\tag{3}
\]

The bulk average is normalized by the actual adjoint-plus-fundamental partition function. There is no independent scalar normalization of the auxiliary sum in (3). Then

\[
\boxed{
[q^N]\langle X_P(x)\rangle\text{ is polynomial in }x,
\qquad \deg_x\le r+fN.
}
\tag{4}
\]

For the horizontal integrand, \(r=2\) and \(P(x)=x+m\). This gives degree at most \(N+2\), rather than a fixed cubic or quadratic degree.

The source ingredients are [Nekrasov's added-box identities (127), (139), (141)](https://arxiv.org/html/1512.05388v2#S5.SS1.SSS5) and its adjoint auxiliary expression (153). The following proof inserts the extra polynomial explicitly, so it does not invoke that paper's fixed-degree asymptotically conformal conclusion outside its hypotheses.

## Residue pairing

For an addable corner \(t\) of \(\nu\), direct hook telescoping gives

\[
\frac{H_{\nu+t}}{H_\nu}
=\mathbf S(M)
\frac{\prod_{b\in\partial_+\nu\setminus\{t\}}
\mathbf S(\sigma_t-\sigma_b-\epsilon)}
{\prod_{b\in\partial_-\nu}
\mathbf S(\sigma_t-\sigma_b)}.
\tag{5}
\]

Adding a physical box of tautological weight \(w\) changes the bulk profile by

\[
\frac{Y_{\rm tot}^{\lambda+s}(z)}{Y_{\rm tot}^{\lambda}(z)}
=\mathbf S(w-z).
\tag{6}
\]

At \(x=w-\sigma_t\), the product in (5) is precisely the change of all spectator profile factors in the character. The remaining factor \(\mathbf S(M)\), together with the two source residue identities, pairs the pole from \((\lambda+s,\nu)\) with the opposite residue from \((\lambda,\nu+t)\). The sign in the source is \((-1)^{2r-1}=-1\) for one adjoint loop.

The fundamental factor also matches exactly: the new physical box contributes \(P(w)\), and the new auxiliary box contributes \(P(x+\sigma_t)=P(w)\) at the paired pole. The two terms have the same total instanton degree. Thus every coefficient contains a finite cancellation of finite spectral poles. Start with generic parameters, where these poles are simple, and continue the resulting rational identity to regular specializations. This proves the pole cancellation without a beta-function restriction.

Each auxiliary summand has large-\(x\) degree \(r+f|\nu|\). At total degree \(N\), \(|\nu|\le N\); dividing by the bulk partition function cannot raise this bound. A rational function without finite poles is polynomial, proving (4). All arguments are coefficientwise and require no ordinary convergence of the instanton sum.

## Mass slice and classical limit

At \(m=a\), the fundamental first-box factor kills every nonempty partition in the \(-a\) color. For generic spectral parameter the character insertion has no pole in this mass specialization, so it does not revive those zero weights. The surviving finite-\(h\) total profile is

\[
Y_{\rm tot}(x)=(x+a)Y_\mu(x-a).
\tag{7}
\]

This convention follows directly from source (127): the tautological weight is \(a+c_s\), and the corresponding spectral factor is \(x-a-c_s\). The fundamental factor is therefore \(P(x)=x+m\), giving \(A+v\) at \(x=a+v\).

The classical factorization proved in [the spectral-operator note](horizontal-spectral-operator.md), equation (13), applies to every boundary monomial in (3). At each \(q\)-degree only finitely many auxiliary partitions occur. On \((\epsilon_1,\epsilon_2)=(h,-h)\), the auxiliary hook factor tends to one. Thus (4) gives the exact classical relation

\[
\left[
\sum_\nu q^{|\nu|}\prod_{s\in\nu}(x+m+Mc_s)
\frac{\prod_{t\in\partial_+\nu}\mathcal Y_{\rm tot}(x+Mc_t)}
{\prod_{t\in\partial_-\nu}\mathcal Y_{\rm tot}(x+Mc_t)}
\right]_{x^{<0}}=0,
\tag{8}
\]

where here \(c_s=i-j\). Its \(q^N\) coefficient has leading term \(p(N)x^{N+2}\), with \(p(N)\) the number of partitions of \(N\). The increasing degree is therefore essential.

For \(v=x-a\), cancellation of the inactive-color corner factors rewrites the complete classical character as

\[
\mathcal X(v)=(v+A)\sum_\nu q^{|\nu|}
\prod_{s\in\nu}r_A(v+Mc_s)
\frac{\prod_{t\in\partial_+\nu}\mathcal Y(v+Mc_t)}
{\prod_{t\in\partial_-\nu}\mathcal Y(v+Mc_t)}.
\tag{9}
\]

The elementary identity used here is

\[
\frac{\prod_{\partial_+\nu}(b+Mc)}{\prod_{\partial_-\nu}(b+Mc)}
=b\prod_{s\in\nu}\frac{(b+Mc_s)^2-M^2}{(b+Mc_s)^2}.
\]

Combining it with the fundamental box factor \(b+Mc_s\) gives exactly the rational content potential in (9).

## Diagonal-corner reduction

Treat all shifted symbols \(\mathcal Y(v+jM)\) as independent commuting variables. Every auxiliary partition belongs to one of three classes: it has an addable corner of content zero, it has a removable corner of content zero, or it has neither. Adding the content-zero diagonal box bijects the first two classes. The ratio of the paired terms in (9), after the outside factor \(v+A\) is removed, is

\[
q r_A(v)\frac{\mathcal Y(v-M)\mathcal Y(v+M)}{\mathcal Y(v)^2}.
\tag{10}
\]

Consequently there are auxiliary series \(U(v),B(v)\), independent of the unshifted symbol \(\mathcal Y(v)\), such that

\[
\frac{\mathcal X(v)}{v+A}
=U(v)+B(v)\left[
\mathcal Y(v)+q r_A(v)
\frac{\mathcal Y(v-M)\mathcal Y(v+M)}{\mathcal Y(v)}
\right],\qquad B(v)=1+O(q).
\tag{11}
\]

This is an exact combinatorial grouping, not a truncation to the first two auxiliary partitions.

For generic masses, every coefficient of \(U,B\) is regular at \(v=0\): their profile arguments have nonzero shifts \(jM\), and their rational content factors have nonzero constant denominators. One may first take \(A/M\notin\mathbb Z\), and subsequently continue coefficientwise wherever defined. By (4), the left side of (11) is regular at \(v=0\). Since \(B=1+O(q)\) is invertible in the local formal ring, the bracket in (11) is regular there.

Finally (2) follows directly from the fixed-point profile: at each instanton degree only finitely many inverse-spectral terms can survive the coefficientwise classical limit, and every non-vacuum term decays at spectral infinity. Taking the principal part of the bracket in (11) now proves (1). Thus the all-partition Ward relation reduces to a closed recursive projection equation for the active classical profile.

## Boundary interpretation

If an analytic realization with a principal cut and separated translated cuts is constructed, (11) gives

\[
\mathcal Y_+(v)\mathcal Y_-(v)
=q r_A(v)\mathcal Y(v-M)\mathcal Y(v+M)
\tag{12}
\]

across a nontrivial principal jump. Indeed the other factors in (11) continue across that cut, and equality of the two values of the bracket factors into the product relation. Formula (12) is conditional on that analytic realization. The coefficientwise projected equation (1) does not require it and is already proved.

Neither equation supplies a finite-genus curve or an evaluated period automatically. The fundamental factor has changed both the content potential and the spectral degree at every instanton order; replacing (8) by the adjoint-only linear theta identity would discard this change.
