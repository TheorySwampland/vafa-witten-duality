# Exceptional extension and the mixed numerical operator

Date: 2026-11-15. Status: new derived-complex construction and mixed numerical reduction, awaiting independent review. The actual common-heart stability path and proper auxiliary master spaces remain under construction. No total VW blowup formula is asserted here.

## Result

There is a useful improvement over comparing virtual normal $K$-classes. The universal extension has two deformation triangles, and taking the spectral Higgs cone commutes with both triangles at the level of complexes and Atiyah maps. Its local extension chart is a derived Grassmann zero locus, whose ordinary relative virtual pushforward is genuinely independent of the Higgs section.

For the intended **total numerical invariant**, a stronger existing theorem then applies. Once the actual mixed master fixed locus has the determinant/trace comparison of [the trace note](trace-framed-flop.md), its operation is an ordinary operational vertex bracket acting on a reduced positive-rank class and an unreduced exceptional class. KLT's rigidity proposition evaluates that bracket using only the threefold Euler pairing:

$$
\chi_{\operatorname{Tot}K_Y}(S_m,E)=-r,
\qquad S_m=\mathcal O_C(-m-1).
\tag{1}
$$

Thus the surviving mixed numerical operation has no dependence on the Higgs differential or local point descendants. This is a module action of exceptional classes on reduced positive-rank classes. It is not an unrestricted quantum-torus bracket on all reduced classes: actual walls with two positive-rank factors vanish by the extra $p_g$ cosection.

## Universal deformation triangle

Let $Y\to X$ be a one-point surface blowup, $V=\operatorname{Tot}K_Y$, and $S=\mathcal O_C(-1)$. Work with a universal extension over a parameter stack $B$,

$$
0\longrightarrow F\longrightarrow E\longrightarrow S\boxtimes U\longrightarrow0.
\tag{2}
$$

Here $U$ is locally free on $B$, and the objects are perfect on the smooth surface. Write $T_Y(2)$ for the derived endomorphism complex preserving the filtration (2). One can construct it as the endomorphism complex of the corresponding $A_2$-diagram. There are functorial distinguished triangles

$$
R\operatorname{Hom}_Y(SU,F)
\longrightarrow T_Y(2)
\longrightarrow
R\operatorname{End}_Y(F)\oplus R\operatorname{End}_Y(SU)
\longrightarrow[1],
\tag{3}
$$

$$
T_Y(2)\longrightarrow R\operatorname{End}_Y(E)
\longrightarrow R\operatorname{Hom}_Y(F,SU)
\longrightarrow[1].
\tag{4}
$$

All Hom complexes in a family mean derived relative pushforwards. The connecting maps are Yoneda composition with the universal extension. Consequently (3) and (4) are maps of the actual deformation complexes, rather than identities of their Euler characteristics.

For a Higgs-compatible extension with Higgs field zero on $SU$, commutator with $\phi_E$ maps (3) and (4) to their $K_Y$-twisted versions. Following the convention in KLT's `VW.tex`, include $\kappa^{-1}$ on the twisted target. Taking fibers gives

$$
T_V(2)=\operatorname{Fib}\left(
T_Y(2)\xrightarrow{[\phi_E,-]}
\kappa^{-1}T_Y(2;K_Y)\right),
\tag{5}
$$

and turns (3)–(4) into the identical triangles with the surface Hom complexes replaced by threefold Hom complexes. In a stable category, taking the fiber of a morphism of distinguished triangles is exact, which proves this compatibility without choosing a splitting of (2).

The construction can also be checked explicitly. In a local differential graded model, write

$$
d_E=\begin{pmatrix}d_F&e\\0&d_S\end{pmatrix},
\qquad
\phi_E=\begin{pmatrix}\phi_F&b\\0&0\end{pmatrix}.
$$

The equation that $\phi_E$ is a chain map contains

$$
de=0,
\qquad db+\phi_F e=0,
\tag{6}
$$

with the conventional sign absorbed into $b$. Changes of splitting act by the upper triangular gauge group. Equation (6) retains the coherent homotopy expressing Higgs compatibility. Forgetting this homotopy would lose the obstruction differential in the extension problem.

The passage from these universal Hom maps to tangent, cotangent and Atiyah maps is functorial. [Brav–Dyckerhoff, arXiv:1812.11913v1](https://arxiv.org/abs/1812.11913v1), Proposition 3.3, Lemma 3.4 and Remark 3.19 identify the tangent complex with universal derived endomorphisms and its action with the Atiyah class. Equivalently, modules over $\operatorname{Sym}K_Y^{-1}$ commute with forming an $A_2$-diagram, so the spectral construction applies to the entire diagram (2), including its deformation maps.

## Trace and master weight

Trace on $T_Y(2)$ is the sum of the traces on its two diagonal blocks. It vanishes on both off-diagonal complexes in (3)–(4). Moreover,

$$
\det(S\boxtimes U)=\mathcal O_Y((\operatorname{rank}U)C)
$$

canonically: the resolution $[\mathcal O_Y\to\mathcal O_Y(C)]\otimes U$ cancels the two copies of $\det U$. There is no scalar trace summand to remove from $S$, which has surface rank zero.

Therefore the fixed-determinant, trace-free reduction commutes with the totalization (5) and acts only on the positive-rank diagonal block. At a master fixed point the extension splits, and the two cross complexes have opposite nontrivial master characters. The reduced fixed complex is exactly

$$
\text{positive reduced complex}
\oplus
\text{exceptional ordinary complex},
\tag{7}
$$

while the actual moving complex is built from

$$
R\operatorname{Hom}_V(SU,F),
\qquad R\operatorname{Hom}_V(F,SU).
\tag{8}
$$

The threefold Serre pairing identifies the two directions in (8) as dual, with the canonical character and degree-three shift. Equations (3)–(8) establish the required complex and Atiyah compatibility at the mixed fixed locus. Only after this identification is it legitimate to compute its moving Euler factor from its $K$-class.

## Derived Grassmann chart

Suppose on an open base $B$ the positive factor is orthogonal to the exceptional simple in degree zero:

$$
\operatorname{Hom}_Y(S,F)=\operatorname{Hom}_Y(F,S)=0.
$$

The wall conditions also give

$$
\operatorname{Hom}_Y(S,F K_Y)
=\operatorname{Hom}_Y(F,S K_Y)=0.
$$

By surface Serre duality, the two relative surface Hom complexes are consequently vector bundles in degree one. Put

$$
U_1=\mathcal Ext^1_Y(S,F),
\qquad V_1=\mathcal Ext^1_Y(F,S).
$$

Then the first complex in (8) is the actual two-term complex

$$
R\operatorname{Hom}_V(S,F)
\simeq
\left[U_1\xrightarrow{\phi_*}\kappa^{-1}V_1^\vee\right]
\quad\text{in degrees }1,2.
\tag{9}
$$

Let $p:G=\operatorname{Gr}_B(j,U_1)\to B$, with universal rank-$j$ subbundle $\mathcal W$. Injective extension classes $\mathcal W\to U_1$ lift to Higgs-compatible extensions precisely through a nullhomotopy of

$$
s_\phi:\mathcal W\longrightarrow p^*U_1
\xrightarrow{p^*\phi_*}\kappa^{-1}p^*V_1^\vee.
\tag{10}
$$

Their derived moduli is the derived zero locus of (10). Its ordinary relative tangent complex is

$$
\left[T_{G/B}|_Z\xrightarrow{ds_\phi}
\mathcal W^\vee\otimes\kappa^{-1}p^*V_1^\vee|_Z\right].
\tag{11}
$$

The derivative includes both variation of the subspace and variation of the Higgs field. It is not permissible to set $\phi_*=0$ merely because the Higgs field on $S$ vanishes.

For the ordinary relative obstruction theory (11), there is a genuine bivariant pushforward identity. With $H=\mathcal W^\vee\otimes\kappa^{-1}p^*V_1^\vee$, $z:Z\to G$, and an arbitrary Chow class $\alpha$ on a base change of $B$,

$$
(p z)_*\,z^!p^*\alpha
=p_*\left(c_{\operatorname{rank}H}(H)\cap p^*\alpha\right).
\tag{12}
$$

This is the virtual zero-locus formula; it is independent of the section $s_\phi$, not merely independent of its class in $K$-theory. Outside this orthogonal open set, one must retain the full perfect relative Hom complexes and their automorphism directions. Formula (9) must not be asserted there with $U_1,V_1$ vector bundles.

## The actual surface Quot pushforward

There is also a precise source-level pushforward stronger than an equality of integrated invariants. In [Kuhn–Tanaka, retained source](source/kt-2107.08155v1/main.tex), `prop:qiscohsys` presents the Quot leg $q_1$ on a Grassmannian as the zero locus

$$
\mathcal W\longrightarrow W_1
\quad\text{on}\quad \operatorname{Gr}(j,W_0),
\qquad
R\operatorname{Hom}_Y(E,S)=[W_0\to W_1].
$$

In its pushdown situation, $\operatorname{rank}W_0-\operatorname{rank}W_1=j$. If $\operatorname{rank}W_1=s$, the relative virtual dimension is zero and

$$
p_*c_{js}(\mathcal W^\vee\otimes W_1)=1.
\tag{13}
$$

Only the pure Grassmann term $c_j(\mathcal W^\vee)^s$ contributes, and its degree is one. KT's `prop:obtheoryq` proves the compatible Atiyah obstruction triangles for the two legs, and the unnumbered lemma in `prop:pullbackintegral` proves

$$
(q_1)_*q_1^!=\mathrm{id}
\quad\text{on }A_*(\mathcal M^1_{\hat c}).
\tag{14}
$$

The other leg is the Grassmann bundle in $\mathcal Ext^1_Y(S,F)$, in that order. These source results globally assume coprimality. The derived chart and identity (13) make sense over an arbitrary base carrying the requisite universal complex, but one still has to identify the chosen generalized obstruction morphisms with this model before importing (14).

## Why the extension stack is not the whole symmetric theory

There is an important boundary to (5) and (12). The derived stack of exact triangles in a three-dimensional Calabi–Yau category is naturally **Lagrangian over the three object stacks**, not intrinsically $(-1)$-shifted symplectic. This is [Brav–Dyckerhoff, Corollary 6.5](https://arxiv.org/abs/1812.11913v1). In particular, it is generally incorrect to identify the Higgs extension stack with the shifted cotangent of the surface extension stack.

The relative, rather than absolute, Calabi–Yau completion is the appropriate cotangent correspondence; see [Bozec–Calaque–Scherotzke, arXiv:2006.01069v4](https://arxiv.org/abs/2006.01069v4), Corollaries 6.12–6.13 and Theorems 6.17–6.18. One cannot simply commute absolute Calabi–Yau completion with tensoring by the $A_2$ category.

Thus (12) is an ordinary relative virtual pushforward statement. By itself it is not the full symmetric VW pushforward. For a global Grassmann correspondence one would still need the particular compatible two-term truncations and obstruction-theory triangles for both legs; only then would [Manolache's virtual pullback functoriality, Theorem 4.8](https://arxiv.org/abs/0805.2065), apply.

At an actual KLT master fixed locus, the symmetric theory is supplied independently by symmetrized pullback from the object stack. Equations (3)–(8) then compare its fixed and moving terms with the extension complexes. This is sufficient for the next numerical conclusion and avoids asserting the stronger, presently unconstructed global symmetric Grassmann correspondence.

## Mixed reduced numerical rigidity

Let $a$ be a trace-reduced positive-rank operational invariant on $\mathfrak N_{\beta,L,0}$, and let $b$ be an ordinary exceptional operational invariant of class $\gamma=j[S_m]$. Push $a$ into the unrestricted object stack via its closed determinant-and-trace embedding $i$.

On the mixed split locus, the canonical determinant identity identifies the total determinant/trace fiber with

$$
\mathfrak N_{\beta,L,0}\times\mathfrak M_{\gamma},
$$

with target determinant $L\otimes\mathcal O_Y(jC)$. By (7), its fixed obstruction theory is exactly the external sum defining $a\boxtimes b$; by (8), its moving vertex kernel is the ordinary threefold Hom kernel. Consequently the actual mixed master operation is the ordinary operational bracket

$$
[i_*a,b],
\tag{15}
$$

supported on the target determinant-and-trace fiber. This identification uses the fixed obstruction morphism and its trace reduction, not only the normal $K$-class.

At the intermediate framed master step, the same assertion uses the auxiliary quiver Hom complex: its extra framing terms are the usual ones, and the trace reduction still acts only on the positive object block. KLT's elimination of the auxiliary flags then gives (15) for the unframed wall operation. Thus (15) presupposes that the admissible master spaces in question have been constructed; it is the comparison of their mixed fixed term, not a replacement for the construction.

Now apply [KLT, `background.tex`, Proposition `prop:rigidity`](source/klt-2512.23012v1/background.tex), which holds for arbitrary operational classes. It gives

$$
\boxed{
[i_*a,b](\mathcal O)
=[\chi_V(\beta,\gamma)]_\kappa\,
a(\mathcal O)b(\mathcal O),
}
\tag{16}
$$

where

$$
[n]_\kappa=(-1)^{n-1}
\frac{\kappa^{n/2}-\kappa^{-n/2}}
{\kappa^{1/2}-\kappa^{-1/2}}.
$$

This is a theorem about the virtual operational integration used for VW. It does not substitute Behrend-weighted Euler characteristic for a nonproper virtual invariant. The proof is the residue of the symmetrized normal kernel; its limits at zero and infinity depend only on the rank of the perfect Hom complex. Therefore the differential $\phi_*$ in (9) has legitimately disappeared from (16).

The pairing is explicit. If $r=\operatorname{rank}E$ and $d=c_1(E)C$, surface Riemann–Roch gives

$$
\chi_Y(S_m,E)=-d-r(m+1),
\qquad
\chi_Y(E,S_m)=-d-rm.
$$

The spectral triangle and surface Serre duality consequently yield (1), and

$$
\chi_V(E,jS_m)=jr,
\qquad
\chi_V(jS_m,E)=-jr.
\tag{17}
$$

The result is independent of $c_2$, the exceptional degree, $m$, and $\phi$. It remains valid for perfect positive-rank objects because both sides depend only on their classes.

The distinction from two positive-rank factors is essential. For those factors the total determinant-and-trace fiber is larger than the product of the two individually restricted stacks, and its fixed obstruction theory contains the surviving relative scalar block. Its virtual cycle is zero. Thus its actual wall operation is not the bracket of the two pushed reduced classes. Equation (16) defines the exceptional action on reduced positive classes, not a Lie bracket on the latter.

## Consequence for the universal multiplier

Every surviving iterated simple-wall term has exactly one positive-rank factor. Equations (16)–(17) show that its numerical coefficient depends only on the exceptional numerical invariants, the rank, and the stability combinatorics. The derived differential and point-descendant classes cannot enter. The rigid spherical exceptional category is local to the $(-1,-1)$ curve, so its ordinary framed invariants can be calibrated in that local category independently of the positive factor.

Accordingly, once the actual common-heart wall sequence is constructed and its ordinary endpoints are identified with total VW invariants, the total numerical exceptional operator can be identified by the already established local exceptional wall calculus. This provides an alternative to first proving a global symmetric version of (14). It uses actual operational rigidity after the mixed trace comparison, so it is not an unproved integration map from Toda's entire motivic Hall algebra.

The scalarity theorem for the surface universal series remains useful: [Kuhn–Leigh–Tanaka, §4, `prop: Gamma's are constant`](source/klt-2205.12953v2/04equivariant_results.tex), proves that its $\Omega_n$ are formally independent of every local descendant variable. Its identification with the operator just described must include the same exceptional wall sequence and the standard sign/refinement normalization. It does not follow merely from equality of normal $K$-classes or from the integrated weak structure theorem. No new coefficient computation is needed after those geometric and normalization identifications.

Vertical contributions should be subtracted only at the ordinary local-canonical endpoints. No extraction of a horizontal term from an arbitrary perverse framing is used in (15)–(17).

## Remaining construction

The derived mixed deformation map and its reduced numerical action are available. What remains is the global path of admissible stability conditions with the required torus-fixed properness, and the identification of its endpoints and exceptional combinatorics. The [operational blowup note](operational-blowup-wall.md) records that work. The alternative stronger route through a full symmetric derived Grassmann pushforward additionally needs the specific compatible truncation described above.
