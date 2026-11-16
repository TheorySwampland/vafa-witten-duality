# Two-idempotent saturation weight

Date: 2026-11-15. Status: exact numerical Hilbert–Mumford identity and a conditional saturation argument, awaiting independent review. The global coarse-frame linearization and full master-space identification remain unproved.

## Setting

Normalize one adjacent wall by tensoring so its common surface heart has relative generator

$$
P_0=\mathcal O_Y,\qquad P_1=\mathcal O_Y(C),
$$

and exceptional object $S=\mathcal O_C(-1)$. Let $H$ be pulled back from the original surface. In particular $HC=0$. For a numerical class $\beta$ put

$$
p_\beta(t)=\chi(P_0,E_\beta(tH)),
\qquad
h_\beta(t)=\chi(P_0\oplus P_1,E_\beta(tH)).
$$

Riemann–Roch gives the exact polynomial relation

$$
\boxed{h_\beta(t)=2p_\beta(t)+d_\beta,\qquad
d_\beta=-c_1(\beta)C-r_\beta.}
\tag{1}
$$

Indeed $\chi(E(-C)) - \chi(E)=-c_1(E)C+\frac{r}{2}(C^2+K_YC)$, while $C^2=K_YC=-1$. Twisting by $tH$ changes none of these intersections. The identity holds for coherent wall sheaves with exceptional torsion as well as torsion-free ones. Equivalently it holds for the corresponding classes in the perverse module heart.

Fix a target class $\alpha$ and a sufficiently large integer $n$ so the faithful generator framing is exact and generated for the finite relevant coarse-semistable class set. Write

$$
a_0=p_\alpha(n),\qquad a_1=p_\alpha(n)+d_\alpha,
\qquad R=a_0+a_1=h_\alpha(n).
$$

The source basis group is $\mathrm{GL}(V_0)\times\mathrm{GL}(V_1)$ with dimensions $a_0,a_1$. Physical full flags lie in $V_0\oplus V_1$; they need not respect this decomposition.

## Actual coarse factors

If $\beta$ has the same reduced corner Hilbert polynomial as $\alpha$, then

$$
p_\beta(t)=u_\beta p_\alpha(t),\qquad
u_\beta=\frac{r_\beta}{r_\alpha}.
\tag{2}
$$

For exceptional classes, take $u_\beta=0$ and $p_\beta=0$. Thus the two actual framing dimensions of a coarse factor are

$$
\dim\operatorname{Fr}_0(E_\beta)=u_\beta a_0,
\qquad
\dim\operatorname{Fr}_1(E_\beta)=u_\beta a_0+d_\beta.
\tag{3}
$$

The centered character

$$
\chi_{\mathrm{exc}}(w_0,w_1)
=w_1-\frac{a_1}{a_0}w_0
\tag{4}
$$

is zero on the total dimension vector. Clearing its denominator makes it an integral character of the product basis group. On an actual factor it is

$$
\chi_{\mathrm{exc}}(\beta)=d_\beta-u_\beta d_\alpha
=-c_1(\beta)C+\frac{r_\beta}{r_\alpha}c_1(\alpha)C.
\tag{5}
$$

Consequently the adjacent exceptional-degree refinement is a scalar multiple of this character on coarse factors. No recovery of surface rank by finite differences of arbitrary section-space dimensions is used.

## Exact defect identity

Consider one step of a one-parameter subgroup filtration in a module Quot presentation. Let its section subspaces have dimensions $w_0,w_1$, and let their generated module have class $\beta$. Assume the corner step is already saturated and has equal coarse phase, so

$$
w_0=u_\beta a_0.
$$

Write the remaining saturation defect as

$$
b=u_\beta a_0+d_\beta-w_1\ge0.
$$

For an auxiliary large twist $\ell$, the standard centered determinant-of-cohomology weight is, with the convention that nonnegative weights are semistable,

$$
Q_{n,\ell}(\beta;w_0,w_1)
=R h_\beta(\ell)-(w_0+w_1)h_\alpha(\ell).
\tag{6}
$$

Using (1)–(3), direct expansion gives

$$
\boxed{
Q_{n,\ell}(\beta;w_0,w_1)
-2\bigl(p_\alpha(n)-p_\alpha(\ell)\bigr)
\chi_{\mathrm{exc}}(w_0,w_1)
=Rb.
}
\tag{7}
$$

For clarity, the determinant weight before correction is

$$
2\bigl(d_\beta-u_\beta d_\alpha\bigr)
\bigl(p_\alpha(n)-p_\alpha(\ell)\bigr)
b h_\alpha(\ell),
$$

whereas (4) equals $d_\beta-u_\beta d_\alpha-b$. Their difference is $b[h_\alpha(\ell)+2p_\alpha(n)-2p_\alpha(\ell)]=Rb$.

The correction in (7) is a character twist. Thus, whenever (6) is realized by the actual module Quot determinant line, this correction does not change its underlying line bundle. It only changes the linearization. It has zero weight on every saturated coarse submodule and strictly positive weight on every unsaturated second component.

For a weighted filtration with positive successive weight gaps $c_j$, its corrected weight is

$$
R\sum_j c_jb_j.
\tag{8}
$$

This is stronger than a limiting or asymptotic cancellation: the equality is exact for every $n,\ell$ for which the framing spaces are the stated cohomology groups.

## Conditional saturation argument

Suppose a projective parameter construction has supplied the following facts.

* Its coarse linearization has semistable corner sheaves with the correct section frames; every filtration of zero coarse weight has saturated corner steps and coarse-equal generated submodules.
* Its one-parameter subgroup limits are the Rees limits of the actual $\mathcal A$-submodule images of the section filtration.
* The universal determinant line has weight (6), and the physical flag determinant lines have their usual intersection-dimension weights.

Then (7) proves the needed saturation step at vertex one. Replace every section step by the full generator framing of its module image. This preserves the module image and gives a nested saturated filtration, because the framing functor is exact and generates every relevant coarse factor.

The change in any fixed auxiliary character is bounded by a constant times $\sum_j c_jb_j$. The same is true for the physical flag determinant weights: adding $b_j$ dimensions to a step changes every flag intersection dimension by at most $b_j$, and the flag has finitely many fixed coefficients. Hence there is a constant $C$ such that the difference in the desired auxiliary weight is bounded in absolute value by

$$
C\sum_j c_jb_j.
$$

Add a sufficiently large power of the corrected determinant linearization (7), with coefficient greater than $C/R$. Any nonsaturated filtration then has strictly larger total weight than its saturation. A destabilizing filtration can therefore be replaced by a saturated destabilizing filtration. Conversely, every genuine KLT subobject supplies its saturated section filtration. On those filtrations the correction is zero, so the desired KLT inequalities are unchanged.

The usual large-primary-weight step can then exclude filtrations of nonzero coarse weight, provided the stated projective coarse parameter and its finite Hilbert–Mumford state set have actually been constructed. Neither that parameter construction nor its matching is inferred from (7).

## Remaining global identification

The [pushout pair construction](pushout-wall.md) provides a projective ambient space using coherent-source corner pairs, module Quot and a full flag variety. To apply the preceding argument one must still produce its coarse linearization with the first property above, in particular the condition that

$$
V_0\longrightarrow H^0(F(n))
$$

is the correct corner section frame. A corner pair may initially have several source summands, so the required statement is more than ordinary projectivity of its stable-pair moduli. The character (4) and identity (7) do not establish this first property by themselves.

Once that coarse-frame identification is proved, (7) supplies a concrete saturation linearization without the spurious subrepresentation problem in [the earlier GIT diagnostic](finite-algebra-git.md). The master-line comparison then has to use the same actual parameter construction. No complete generalized blowup identity is asserted at this stage.
