# Common twist and rank scope of the exceptional master

Date: 2026-11-15. Status: extension of the established full-flag construction to the generator and finite charge sets used by the all-rank endpoint theorem, awaiting independent review. The source order matters: the two perverse conventions have different constants in their Hilbert polynomials.

## Source convention

Let \(p:Y\to X\) be the blowup at a point, let \(C\) be its exceptional curve, and put \(H=p^*H_0\). Thus

$$
HC=0,\qquad C^2=K_YC=-1.
$$

Write \(k=L/2\in\mathbb Z\). The generator in [the general endpoint theorem](general-blowup-higgs-endpoint.md) has line sources, in its displayed order,

$$
Q_0=\mathcal O_Y(mC+kH),\qquad
Q_1=\mathcal O_Y((m-1)C+kH).
\tag{1}
$$

For a class \(\beta\), define

$$
p_\beta^+(t)=\chi\bigl(E_\beta(-mC+(t-k)H)\bigr).
$$

The Riemann–Roch difference for tensoring a rank-\(r\) class by \(C\) is

$$
\chi(E(C))-\chi(E)
=c_1(E)C+\frac r2(C^2-K_YC)=c_1(E)C.
$$

Consequently the polynomial for the two sources in (1) is exactly

$$
\boxed{
h_\beta(t)=2p_\beta^+(t)+d_\beta^+,\qquad
d_\beta^+=c_1(\beta)C+r_\beta m.
}
\tag{2}
$$

In particular \(m=0\) gives \(d_\beta^+=c_1(\beta)C\). The common base twist has only translated the variable by the integer \(k\); it contributes no exceptional intersection.

The common-heart convention of [the full-flag construction](full-flag-master.md) instead orders the lower source first:

$$
\widetilde Q_0=Q_1,\qquad \widetilde Q_1=Q_0.
$$

Set

$$
\widetilde E_\beta=E_\beta(-(m-1)C-kH),\qquad
p_\beta^-(t)=\chi(\widetilde E_\beta(tH)).
$$

The normalized sources are now \(\mathcal O_Y,\mathcal O_Y(C)\), and

$$
\boxed{
p_\beta^-=p_\beta^++d_\beta^+,\qquad
d_\beta^-=-d_\beta^+
=-c_1(\widetilde E_\beta)C-r_\beta.
}
\tag{3}
$$

Hence \(h_\beta=2p_\beta^-+d_\beta^-\), with exactly the previous common-heart formula. These are vertex reordering and tensor identifications of the two conventions; the change from (2) to (3) is not just a base twist.

At an adjacent wall, the symbol \(p_\beta\) below always denotes the polynomial of its actual coarse corner. One cannot replace that corner by the other source while keeping the same coarse stability assertion. The corner criterion and determinant-frame argument are transported with the heart and idempotent. Either polynomial notation in (2)–(3) is therefore usable once this corner is specified.

## Saturation identity

Fix the actual corner order and write

$$
h_\beta(t)=2p_\beta(t)+d_\beta.
$$

Let \(\alpha\) be the target, choose the regularity twist \(n\), and put

$$
a_0=p_\alpha(n),\qquad a_1=p_\alpha(n)+d_\alpha,\qquad R=a_0+a_1.
$$

An actual coarse-equal factor satisfies \(p_\beta=u_\beta p_\alpha\). On a zero-coarse-weight filtration, the proof in the full-flag note gives

$$
w_0=u_\beta a_0,\qquad
w_1=u_\beta a_0+d_\beta-b,\qquad b\ge0.
$$

Define

$$
\chi_{\rm exc}(w_0,w_1)=w_1-\frac{a_1}{a_0}w_0,\qquad
Q=R h_\beta(\ell)-(w_0+w_1)h_\alpha(\ell).
$$

Direct expansion gives, with either sign convention for \(d\),

$$
\boxed{
Q-2\bigl(p_\alpha(n)-p_\alpha(\ell)\bigr)
\chi_{\rm exc}(w_0,w_1)=Rb.
}
\tag{4}
$$

Indeed, if \(\delta=d_\beta-u_\beta d_\alpha\), then

$$
Q=2\delta\bigl(p_\alpha(n)-p_\alpha(\ell)\bigr)
+b h_\alpha(\ell),\qquad
\chi_{\rm exc}=\delta-b.
$$

On actual saturated factors the centered exceptional character is \(c_1(\beta)C-u_\beta c_1(\alpha)C\) in convention (2), and its negative in convention (3). The terms involving \(m\), or the rank term in the normalized convention, cancel because \(r_\beta=u_\beta r_\alpha\). Thus the exceptional stability parameter changes sign with the source convention, as required; it is not a change in the wall inequality itself.

The corrected determinant line, its positivity on a deficient second frame, and the bound comparing flag weights with \(b\) therefore remain exactly the ones in the full-flag proof. No restriction on the surface rank enters (4).

## Common base twist in the projective parameter

Tensoring both sources by \(p^*\mathcal O_X(kH_0)\) does not change their endomorphism algebra or the relative perverse heart. Their module components are tensor-translated by its inverse, and their framing values are the previous ones at \(n-k\). Polynomial order and equality of reduced polynomials are preserved by this common integral translation.

In the coherent-source pair construction, the first corner source is the corresponding shifted line source. Choosing \(n-k\) sufficiently large gives the same square corner frame. Its determinant section and coarse line are

$$
\det\sigma_0,\qquad
\pi^*A^N\otimes\det p_*F(n-k)\otimes\det(V_0)^{-1},
$$

if \(F\) denotes the untwisted corner family. Equivalently, absorb the base twist into \(F\) and retain \(n\). The proof of [the coarse-frame theorem](coarse-frame-line.md) and the coherent-source pushout proof apply verbatim. They do not require either source bimodule to be locally free on the nilpotent contraction scheme.

## Repeated source and endpoint framing

The source sum used for framing independence requires positive multiplicities of the two source types. Here is the exact extension, including repetitions of the noncorner type.

Use \(a\ge1\) copies of the corner source and \(b\ge1\) copies of the other source, and set \(A=a+b\). The total framing polynomial is

$$
h^{a,b}_\beta(t)=A p_\beta(t)+b d_\beta.
\tag{5}
$$

Each copy has its own square frame and basis group; repeated sources are not incorrectly treated as one map from a larger vector space to a single corner section space. The product of the \(a\) corner determinant sections forces all those frames to be isomorphisms. The corresponding tensor product coarse line is relatively ample over the sheaf coarse moduli, and deficient-frame instability is detected by scaling a kernel in the relevant copy.

A zero-coarse-weight limit preserves every corner determinant section. Equivariance identifies the weight subspaces of every corner copy with the full section spaces of the same corner filtration. Consequently their combined dimensions are

$$
w_0=a u_\beta p_\alpha(n),\qquad
w_1=b\bigl(u_\beta p_\alpha(n)+d_\beta\bigr)-z,
\qquad z\ge0.
$$

The variable \(z\) is the sum of the saturation defects in the \(b\) other-source copies. Let

$$
a_0=a p_\alpha(n),\qquad
a_1=b\bigl(p_\alpha(n)+d_\alpha\bigr),\qquad
R=h^{a,b}_\alpha(n),
$$

and use the total-dimension character

$$
\chi_{a,b}=w_1-\frac{a_1}{a_0}w_0.
$$

The weighted module determinant line uses \(a\) copies of the first vertex determinant and \(b\) copies of the second. It is relatively ample since both multiplicities are positive. Its centered weight is

$$
Q_{a,b}
=R h^{a,b}_\beta(\ell)-(w_0+w_1)h^{a,b}_\alpha(\ell).
$$

One obtains the exact identity

$$
\boxed{
Q_{a,b}-A\bigl(p_\alpha(n)-p_\alpha(\ell)\bigr)
\chi_{a,b}=Rz.
}
\tag{6}
$$

Indeed, \(\chi_{a,b}=b(d_\beta-u_\beta d_\alpha)-z\) and the uncorrected weight is \(Ab(d_\beta-u_\beta d_\alpha)(p_\alpha(n)-p_\alpha(\ell))+z h^{a,b}_\alpha(\ell)\). The physical full flag lies in the direct sum of all source-copy section spaces. Every flag-weight change is bounded by a constant times the total defect \(z\), so the same saturation domination applies. The exceptional rank-zero factors have zero corner dimensions and positive dimensions at the other source, as before.

At the large-\(m\) endpoint choose \(n=Lm+k\). In the original order (1) the sources become

$$
Q_0(-nH)=\mathcal O_Y(-m\widehat H),\qquad
Q_1(-nH)=\mathcal O_Y(-m\widehat H-C),
\qquad \widehat H=LH-C.
$$

The ordinary Joyce–Song source is the first one. Comparing it with their sum repeats that source, giving \((a,b)=(2,1)\) and \(3p^++d^+\) if this is the corner order, or \((a,b)=(1,2)\) and \(3p^-+2d^-\) in the lower-first common-heart order. Both are covered by (6). In chamber zero the first original source is the ordinary base line source at twist \(n-k\), and the two generator framings agree on the pullback endpoint. This is a comparison of the actual finite source sums, with the framing-independence master already constructed, rather than an assumption about arbitrary framing functors.

## Finite charge scope and Harder–Narasimhan filtration

All uniform choices here are coefficientwise: fix finitely many target charges and finitely many adjacent walls. No single framing twist, nilpotence bound, or GIT linearization is asserted for all second Chern classes simultaneously.

The [all-rank nef theorem](nef-higgs-boundedness.md) supplies the following input for every rank up to the largest fixed target rank.

* Torsion-free \(H\)-Higgs-semistable objects of a fixed charge form a bounded family.
* Saturated invariant equal-\(H\)-slope subobjects and torsion-free quotients have finitely many complete Chern characters and are bounded. Recursion decreases positive rank, so their iterated positive-rank decompositions form a finite class set.
* At every fixed adjacent wall, the exceptional torsion multiplicity satisfies
  \[
  \ell^2+(2k_m+r)\ell\le D_r(E)+C_r.
  \]
  Thus only finitely many torsion multiplicities occur. Pure exceptional factors are finite sums of the one simple object at that wall.

For the normalized coefficient recursion of [the adjacent-wall word](adjacent-wall-word.md), deleting \(jS_m\) lowers the positive discriminant by

$$
j\bigl(j+2\ell+r(2m+1)\bigr)>0
$$

for \(m\ge0\) and \(0\le\ell<r\). Together with the rank-dependent lower bound \(D_r\ge-C_r\), this gives finitely many positive charges and exceptional multiplicities at each prescribed coefficient. One can then close this finite collection under the equal-phase positive decompositions just described.

In the common module heart, the corner of a coarse-equal subobject has polynomial \(u p_\alpha\), with \(u\) one of the finitely many rank ratios. The corner semistable sheaves are therefore bounded. The counit from \(\mathcal A_Ne_0\otimes F\) bounds the exceptional kernel multiplicity by \(\dim\operatorname{Hom}(S,\mathcal A_Ne_0\otimes F)\); fixing a completion class then bounds its exceptional cokernel multiplicity. Quotients of this bounded coherent family and extensions by bounded sums of \(S\) are bounded. This bounds the full coarse-semistable target family, without a rank-two premise. A possibly nonflat counit source is handled by coherent Quot and finite flattening stratification, not by assuming a vector bundle of extension groups.

To bound all its equal-phase subobjects before choosing a framing, let \(N\subset M\) be such a subobject and set

$$
U_N=\mathcal A_Ne_0\otimes e_0N,\qquad
G_N=\operatorname{im}(U_N\longrightarrow M).
$$

The corner families \(e_0N\) are bounded. Relative Hom and finite flattening stratification therefore bound the images \(G_N\) and their quotients in the bounded family \(M\). Now \(N/G_N\) has zero corner and embeds in \(M/G_N\). It is a sum \(S^{\oplus j}\), with

$$
j\le\dim\operatorname{Hom}(S,M/G_N).
$$

The right side is uniformly bounded. Hence all \(N\), all corresponding quotients, and all equal-phase subquotients are bounded and have finitely many numerical classes. This argument does not first assume a common exact framing for those subobjects.

Take the class set to consist of all equal-phase subquotients of the full finite target family. It is already decomposition-closed. Indeed, if \(\beta\) occurs with complementary class \(\gamma\), fix one coarse-semistable object of class \(\gamma\). Any coarse-semistable object of class \(\beta\), direct summed with that complement, belongs to the full target family. Its further equal-phase factors are therefore already in the chosen class set.

Choose a single regularity twist \(n\) for these bounded factor and completion families. The generator framing is then exact and faithful throughout their equal-phase filtrations. The auxiliary rank

$$
r_{\rm aux}(\beta)=h_\beta(n)
$$

is a positive integer for every nonzero module in this scope, including a pure exceptional factor; it is not surface rank. Its additivity bounds the length of a strict module filtration by \(r_{\rm aux}(\alpha)\). Including the finitely many framing and master vertices, the additive length \(r_{\rm aux}(\beta)+\sum_i e_i\) bounds the corresponding quiver filtrations.

There are only finitely many numerical subobject types and flag dimensions for these fixed total types. Thus each rational auxiliary stability has finitely many possible phases. The usual maximal-destabilizing-subobject construction now terminates: choose maximal phase and, within it, maximal additive length; the see-saw property and the sum of two equal-phase subobjects give the unique maximal term, then repeat on the quotient. This proves the Harder–Narasimhan assertion on the equal-coarse-phase bounded scope used by the exceptional master. It does not assert boundedness of arbitrary HN factors of all coherent \(\mathcal A\)-modules.

Finally, the general bound in [the nilpotence note](perverse-nilpotence.md) is \(\phi^{r+\ell}=0\). Taking a maximum over the finite classes and summing over the bounded-length master filtrations gives one finite algebra \(\mathcal A_N\). The projective coherent-source pair, module Quot, full-flag and actual master construction therefore applies to these all-rank data. The proof of finite Hilbert–Mumford state domination depends on the fixed finite parameter spaces, not on a rank-two calculation.

## Azumaya numerical variant

The same calculation applies to an actual module realization of a fixed Brauer-twisted category. Let \(T\) be a locally free twisted reference object of degree \(e\), pulled back from the base, and replace \(E\) by the ordinary module \(\mathcal Hom(T,E)\). Its actual rank is \(e r\), and

$$
c_1(\mathcal Hom(T,E))C=e\,c_1(E)C-r\,c_1(T)C
=e\,c_1(E)C.
$$

The last equality uses that \(T\) is pulled back, so its restriction to \(C\) has degree zero. The constants in (2)–(3) are consequently multiplied by \(e\), and the corner polynomial is the actual module Hilbert polynomial. Equations (4) and (6) are identities in these actual polynomials and still hold exactly. All frame dimensions are integral; no division of a frame dimension by the reference degree is made.

For a reference object with nonzero exceptional degree, the extra constant \(-r\,c_1(T)C\) must instead be retained. It is still independent of the framing exponent, and its rank-proportional part cancels on coarse-equal factors. This paragraph is the numerical and parameter-construction compatibility. The existence of the twisted heart, its bounded families and its trace-reduced obstruction theory are the separate twisted-category inputs.

## Conclusion

The common base twist, the two source conventions, and the endpoint source sum all preserve the exact corrected saturation mechanism. The all-rank nef theorem supplies the bounded equal-phase factor scope that the full-flag proof requires. Thus the full-flag and framing-master construction extends to the specified all-rank endpoint generator, coefficient by coefficient. This supplies its master and fixed-locus properness input; the exceptional operational identity and its determinant, orientation, and refinement normalization remain the separate assembly statements.
