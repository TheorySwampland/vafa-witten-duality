# Finite-algebra GIT and the completion problem

Date: 2026-11-15. Status: an exact idempotent reduction, projectivity of both adjacent completion functors, a failed proposed King-weight construction, and a repaired family-compatibility issue; awaiting independent review. The generalized blowup properness axiom is not proved here.

## Result

The uniform nilpotence result in [the support note](perverse-nilpotence.md) reduces torus-fixed wall objects to modules over a finite coherent algebra $\mathcal A_M$ on the projective surface. This supplies a projective Quot parameter scheme, but does not alone identify its GIT semistability with the operational auxiliary stability.

There is an exact useful reduction. If $e=e_0$ is the nonexceptional idempotent and $\mathcal R=e\mathcal A_Me$ is the corresponding truncated Rees algebra, coarse wall semistability is equivalent to Gieseker semistability of the $\mathcal R$-module $eM$. Thus the coarse part can use ordinary projective sheaf GIT on $\operatorname{Spec}_X\mathcal R$.

The generated completion functor is now proved projective over any flat family of corner modules: the condition $\operatorname{Hom}(M,S)=0$ makes the counit surjective, and fixing the corner Hilbert polynomial forces its corner map to be an isomorphism. This removes the open-isomorphism issue for that functor.

The cogenerated completion functor is also projective: a locally free presentation of the relevant corner bimodule embeds every fresh coinduced fiber into a flat family, and a closed kernel-Quot construction handles the Hom base-change jump. The proof appears at the end of this note.

The remaining issue is the full wall and framed master, including the extra positive-rank stability conditions. A finite GIT presentation must identify its one-parameter filtrations with the actual module filtrations. The explicit calculations below explain why neither finite polynomial interpolation nor a fiberwise kernel/extension description automatically supplies that construction.

## Exact idempotent reduction

Let $\mathcal A$ be a coherent algebra with idempotent $e$, and let $\mathcal R=e\mathcal Ae$. For a left $\mathcal A$-module $M$, the functor $M\mapsto eM$ is exact. If

$$
N_0\subset eM
$$

is any $\mathcal R$-submodule, form the $\mathcal A$-submodule

$$
N=\operatorname{im}\left(\mathcal Ae\otimes_{\mathcal R}N_0\longrightarrow M\right).
$$

Applying $e$ gives

$$
eN=\operatorname{im}\left(\mathcal R\otimes_{\mathcal R}N_0\longrightarrow eM\right)=N_0.
\tag{1}
$$

At the categorical wall, the semigenerator polynomial is precisely the polynomial of $eM$, up to the fixed normalization. Surface rank is likewise the leading-rank invariant of $eM$. Every $\mathcal A$-submodule therefore gives a tested $\mathcal R$-submodule, and (1) lifts every tested $\mathcal R$-submodule. It follows that

$$
\boxed{M\text{ is coarse-wall semistable}
\iff eM\text{ is Gieseker semistable as an }\mathcal R\text{-module}.}
\tag{2}
$$

An object annihilated by $e$ has zero wall numerator and is an equal-phase exceptional factor. It is not discarded. Conversely, a nonzero lower-dimensional submodule of $eM$ has positive wall numerator and is forbidden, giving the required purity of $eM$.

Because $\mathcal R$ is finite and commutative over $\mathcal O_X$, its coherent modules are coherent sheaves on the projective scheme $\operatorname{Spec}_X\mathcal R$. Thus the usual sheaf GIT theorem applies to this coarse factor. This is an $\mathcal R$-module assertion, not a claim that ordinary pushforward produces a $K_X$-Higgs field; the latter fails in [the explicit example](operational-blowup-wall.md).

The two-slice construction of [Álvarez-Cónsul–King, Theorem 5.10](https://arxiv.org/abs/math/0602032) is relevant here. It includes the required comparison between subrepresentations and saturated sheaf subobjects. Its theorem must not be replaced by an arbitrary extraction of Hilbert-polynomial coefficients from a truncated section representation.

## A false rank extraction

Here is an explicit failure of that replacement. Let

$$
E=\mathcal O_{\mathbb P^2},\qquad
P(n)=\chi(E(n))=\frac{(n+1)(n+2)}2.
$$

The sheaf $E$ is Gieseker stable. Consider its section representation in three consecutive degrees $n,n+1,n+2$, with the usual forward multiplication arrows and relations. The full dimension vector has second finite difference one, so one might try to assign to an arbitrary subrepresentation $W$ the numerical rank

$$
\widetilde r(W)=w_{n+2}-2w_{n+1}+w_n
$$

and the wall character

$$
\theta(W)=w_n-P(n)\widetilde r(W).
\tag{3}
$$

The total representation has $\theta=0$. But it has the subrepresentation

$$
W=(0,H^0(E(n+1)),H^0(E(n+2))).
$$

All arrows go forward, so this is a subrepresentation even after imposing the multiplication relations. Its purported rank is

$$
\widetilde r(W)
=P(n+2)-2P(n+1)
=-\frac{n(n+3)}2.
$$

For every $n\ge1$,

$$
\theta(W)=\frac{n(n+3)}2P(n)>0.
$$

Thus (3) makes the representation unstable even though $E$ is stable. The artificial subrepresentation does not have the section dimensions of a regular sheaf subobject. Increasing the common twist does not remove it.

This disproves the displayed finite-difference recipe, not the two-slice theorem or the existence of a correct GIT construction. In the proposed blowup argument, the repair is to use the coarse idempotent theorem (2), and only then impose the auxiliary character on actual completion filtrations.

## The auxiliary character once filtrations are identified

The KLT auxiliary condition is lexicographic. On a coarse-equal-phase subobject of class $(\beta,\vec d)$, its second coordinate is

$$
\frac{s\lambda(\beta)+\vec c\cdot\vec d}{r_{\mathrm{aux}}(\beta)}.
$$

Here $r_{\mathrm{aux}}$ is the positive framing rank, not surface rank. For total class $(\alpha,\vec d_\alpha)$, clearing denominators gives exactly the additive character

$$
\Theta_{\mathrm{aux}}(\beta,\vec d)
=r_{\mathrm{aux}}(\alpha)
\bigl(s\lambda(\beta)+\vec c\cdot\vec d\bigr)
-r_{\mathrm{aux}}(\beta)
\bigl(s\lambda(\alpha)+\vec c\cdot\vec d_\alpha\bigr).
\tag{4}
$$

For a pure framing subobject, $r_{\mathrm{aux}}(\beta)=0$, and its sign is the same sign used in KLT's infinite-phase clause. On genuine coarse-equal-phase module subobjects, (4) is therefore precisely the required test. Its coefficients are rational and can be cleared to integers.

On a finite set of possible dimension vectors and numerical types, finitely many lexicographic characters can be combined by successively separated integer coefficients: after clearing denominators, choose each preceding coefficient larger than the maximum possible absolute contribution of all following terms. The resulting single character has the prescribed lexicographic sign on that finite set.

This is an exact numerical lemma, but its hypothesis matters. It presupposes that the relevant finite-dimensional filtrations are the actual module/flag filtrations. Example (3) shows why the lemma cannot prove that hypothesis. Once a finite presentation with this property is constructed, [King's Theorem 4.1](https://doi.org/10.1093/qmath/45.4.515) supplies the GIT equivalence. The KLT flag-injectivity result then identifies the auxiliary vector-space data with relative flag data; no separate finite-difference rank is needed.

## A nonflat counit source

The relative completion can be described fiberwise by the counit

$$
U=\mathcal Ae\otimes_{\mathcal R}F\longrightarrow M,
\qquad F=eM.
$$

Its kernel and cokernel are annihilated by $e$. In the conifold case these are sums of the exceptional simple $S$. Bounded $F$ and fixed numerical data bound their multiplicities. It is tempting to turn this directly into Grassmann and extension bundles over the base moduli. The counit source need not be flat in such a family.

For an explicit local calculation, set

$$
R=\mathbb C[u,v,a,b]/(ub-va),\qquad J=(u,a).
$$

The rank-one reflexive module $J$ is a corner of the standard conifold algebra $\operatorname{End}_R(R\oplus J)$, up to opposite-algebra convention. It has a presentation with generators $u,a$ and relations

$$
(-a,u),\qquad(-b,v).
$$

For an $R/(a,b)=\mathbb C[u,v]$-module $F$, this gives

$$
J\otimes_R F
\cong F\oplus F/(u,v)F.
\tag{5}
$$

Now take the flat family of point ideals

$$
F=(u-t,v)\subset\mathbb C[u,v,t].
$$

The family is flat over $\mathbb C[t]$, but

$$
F/(u,v)F\cong\mathbb C[t]\oplus\mathbb C[t]/(t).
$$

Its fiber dimension is one for $t\ne0$ and two at $t=0$. Therefore (5), and hence the relevant counit component, is not flat over the base. Adding a fixed point ideal gives the same phenomenon inside a rank-two, zero-determinant, even-charge semistable family.

This is not an obstruction to the relative Grothendieck Quot scheme. Its source may be coherent and nonflat; the quotient is the part required to be flat. It is an obstruction to silently treating the kernel and extension parameter spaces as vector bundles of constant rank, or to deriving global properness merely by stratifying into those fiberwise descriptions.

## The remaining completion condition

One can enlarge the coherent source by

$$
U\oplus\mathcal Ae_1\otimes W\otimes\mathcal O_X(-k)
$$

and take a relative projective module Quot scheme. The condition that its universal kernel is preserved by the algebra is closed. This produces a legitimate projective parameter scheme.

It still permits the $e_0$-component of the quotient to be generated partly by the added summand. To represent completions of the fixed $F$, one needs the induced map

$$
F\longrightarrow e_0M
$$

to be an isomorphism. With equal Hilbert polynomials, surjectivity would imply that it is an isomorphism, but surjectivity here is initially an open condition. The closed module-Quot construction by itself does not show that its GIT semistable boundary remains inside this open locus.

At the level of an actual finite-dimensional conifold representation, one can instead fix the vector space at vertex zero and its $R$-action from the outset. The completion equations are then closed. All oriented cycles involving the exceptional vertex pass through vertex zero; adding the acyclic framing quiver creates no new cycles. The trace-cycle invariant theorem of [Le Bruyn–Procesi](https://doi.org/10.2307/2001477) consequently gives the expected relative affine quotient, and the character quotient is projective over that quotient.

This proves the following conditional implication: if the coherent completion functor, including its families and one-parameter limits, is identified with such a finite relative representation problem, and the coarse and auxiliary characters are (2) and (4), then its King quotient is projective over the coarse projective $R$-module moduli. This is the properness statement needed by the nilpotent cutoff argument.

The finite relative presentation and its filtration comparison are not supplied merely by the trace-cycle theorem. The exceptional vertex component is a sheaf of positive rank away from the point, rather than a finite-dimensional vector space; only its defect from the fixed corner module is supported at the point. A uniform jet construction or a relative completion construction must retain that distinction and prove compatibility across the jump in (5).

## Scope of the nearest general theorem

[Maslovarić–Seppänen, arXiv:1710.00371v2](https://arxiv.org/abs/1710.00371v2), provides a precise quiver-sheaf embedding and stability theorem, but its construction requires nonzero nonnegative polynomial weights at every vertex and vertex sheaves pure of the same dimension. Its main stability comparison is restricted to the equal numerator/denominator weight regime; its projectivity theorem also assumes an acyclic quiver. The present wall, with its polynomial annihilating $S$ and its allowed two-dimensional plus exceptional zero-dimensional factors, falls outside those hypotheses.

Finite algebra relations do solve one elementary extension issue independently: over a DVR, extend a generic underlying sheaf to a coherent lattice $F_0\subset j_*F_K$, and replace it by $\mathcal A_RF_0$. Finiteness over $\mathcal O_{X_R}$ makes this coherent, and its inclusion in $j_*F_K$ makes it DVR-flat. This extends the module structure, but does not prove that the extended object can be made semistable for the particular coarse-plus-auxiliary criterion.

The remaining assertion is therefore concrete: prove the finite relative completion presentation, or prove a compatible semistable reduction theorem for these exact module/flag inequalities. The support bound, idempotent reduction, and invariant-cycle calculation substantially restrict that assertion, but do not yet replace it.

## The generated completion functor is projective

The open-isomorphism issue above disappears if the completion has no exceptional quotient. Here is a family-level statement.

Let $T$ be a parameter scheme, and let $F$ be a $T$-flat coherent $\mathcal R_T$-module on $X\times T$ with fixed Hilbert polynomial $P_F$. Assume that coherent modules annihilated by $e$ are finite sums of the exceptional simple $S$; this holds for the conifold contraction algebra. Put

$$
U=\mathcal A_Te\otimes_{\mathcal R_T}F.
$$

This source is coherent and commutes with arbitrary base change, although it need not be flat. Consider the functor of $T$-flat coherent $\mathcal A_T$-modules $M$ with a specified isomorphism $eM\cong F$, fixed total Hilbert polynomial $P_M$, and

$$
\operatorname{Hom}_{\mathcal A}(M_t,S)=0
\qquad\text{for every geometric }t.
\tag{6}
$$

This functor is represented by a projective $T$-scheme.

First, the counit

$$
c_M:\mathcal Ae\otimes_{\mathcal R}eM\longrightarrow M
$$

is surjective exactly when (6) holds. Its cokernel is annihilated by $e$. If nonzero, that cokernel has an $S$-quotient, giving a nonzero map $M\to S$. Conversely, every map $M\to S$ kills the counit image because

$$
\operatorname{Hom}_{\mathcal A}
(\mathcal Ae\otimes_{\mathcal R}eM,S)
\cong\operatorname{Hom}_{\mathcal R}(eM,eS)=0.
$$

Thus the desired objects are precisely quotients of $U$.

Take the ordinary relative Quot scheme of the coherent source $U$ with quotient Hilbert polynomial $P_M$. The locus where the universal kernel is preserved by $\mathcal A$ is closed, giving the projective module-Quot scheme. Its universal quotient $M$ is flat over the parameter scheme. The idempotent splitting

$$
M=eM\oplus(1-e)M
$$

makes $eM$ flat as well. Therefore its Hilbert polynomial is locally constant. Requiring it to equal $P_F$ selects an open-and-closed union of components of the projective module-Quot scheme, hence a projective subscheme.

On this subscheme, applying $e$ to the universal quotient gives a surjection

$$
F=eU\twoheadrightarrow eM
$$

between flat families with equal fiber Hilbert polynomials. Each fiber map is an isomorphism: its kernel is coherent with zero Hilbert polynomial. Flatness of the quotient makes formation of this kernel commute with base change, and Nakayama's lemma then makes the universal kernel zero. Consequently

$$
\boxed{eM\cong F\quad\text{universally}.}
\tag{7}
$$

No open condition imposing an additional isomorphism is left. Finally, an automorphism of a quotient $M$ that is the identity on $eM=F$ is the identity on $M$, since the counit generates $M$. Hence the scheme represents the completion functor with its specified corner identification, not only its coarse quotient.

This result is compatible with arbitrary base changes of the flat family $F$. The nonflat source calculation (5) causes no problem for this construction.

The scope is deliberately narrower than the full chamber or master problem. If $F$ is strictly semistable, the adjacent stability may also test proper positive-rank factors with the same reduced polynomial. Condition (6) does not impose those tests. The theorem gives a projective relative parameter for generated completions, on which those additional conditions and the KLT flag stability must still be identified. It does not establish the whole auxiliary master properness axiom.

## The cogenerated fiber and its base-change issue

For a single corner module $F$, coinduction is

$$
J_F=\mathcal Hom_{\mathcal R}(e\mathcal A,F).
$$

The unit $M\to J_F$, with $F=eM$, is injective exactly when

$$
\operatorname{Hom}_{\mathcal A}(S,M)=0.
$$

Indeed, the kernel is annihilated by $e$, while adjunction gives
$\operatorname{Hom}_{\mathcal A}(S,J_F)=0$. Let

$$
C_F=\operatorname{im}\left(
\mathcal Ae\otimes_{\mathcal R}F\longrightarrow J_F
\right).
$$

Every cogenerated completion embeds as an intermediate module

$$
C_F\subset M\subset J_F.
$$

The quotient $J_F/C_F$ is annihilated by $e$. Since the contraction algebra is the field at the exceptional point, its submodules are ordinary vector subspaces. For fixed $F$ and fixed class of $M$, the cogenerated completion functor is therefore a Grassmannian, possibly empty. This proves fiberwise projectivity.

Turning these Grassmannians into one family requires care: coinduction can fail to commute with base change. In the local conifold notation of (5), one has

$$
J^\vee=\operatorname{Hom}_R(J,R)\cong (u,v)
$$

as $R$-modules. The isomorphism sends the generators $u,v$ to the multiplication maps $1,v/u$ on $J=(u,a)$; the identity $va=ub$ verifies that the second multiplication map lands in $R$.

For modules annihilated by $a,b$, coinduction at the other vertex consequently contains the functor

$$
\operatorname{Hom}_{B}(\mathfrak m,F),
\qquad B=\mathbb C[u,v],\quad\mathfrak m=(u,v).
$$

Use again the flat family $F=(u-t,v)\subset B[t]$. As a relative sheaf of modules,

$$
\operatorname{Hom}_{B[t]}(\mathfrak m B[t],F)=F.
\tag{8}
$$

To verify (8), compose a map with $F\hookrightarrow B[t]$. Since
$\operatorname{Hom}_{B[t]}(\mathfrak m B[t],B[t])=B[t]$, it is multiplication by an element $f$. Its image lies in $F$ precisely when $fu,fv\in F$. The second condition is automatic; modulo $F$, the first is $t\bar f=0$ in $B[t]/F\cong\mathbb C[t]$. Hence $f\in F$.

After setting $t=0$, however,

$$
\operatorname{Hom}_{B}(\mathfrak m,\mathfrak m)=B,
$$

whereas the specialization of the relative Hom in (8) is $\mathfrak m$. The natural base-change map is the strict inclusion

$$
\mathfrak m\hookrightarrow B.
\tag{9}
$$

Thus the naive relative coinduced sheaf does not have the required coinduced fibers. A relative Grassmannian built from it without addressing (9) has not been identified with the intended cogenerated completion functor.

This is a failure of that presentation, not a counterexample to properness of the cogenerated moduli. In particular, the dimension jump in the full coinduced fiber can change the prescribed exceptional Hilbert polynomial. The following construction repairs the family presentation and proves projectivity for fixed-class cogenerated completions.

## The cogenerated completion functor is projective

Keep a flat family $F$ of corner modules over a parameter scheme $T$. Work on the projective scheme $Z=\operatorname{Spec}_X\mathcal R$. Assume the algebra has the rank-one block form of the conifold NCCR, or is a central quotient of that algebra. Write

$$
A_{ij}=e_i\mathcal Ae_j,\qquad A_{00}=A_{11}=\mathcal R,
\qquad B=A_{01},\qquad D=A_{10}.
$$

The product of $b\in B$ and $d\in D$ gives a scalar
$\langle b,d\rangle\in\mathcal R$. The two diagonal products identify with this same scalar. The rank-one relation is

$$
\langle b',d\rangle b=\langle b,d\rangle b'
\quad\text{in }B.
\tag{10}
$$

For $\mathcal A=\operatorname{End}_{R}(R\oplus J)$ with $R$ normal and $J$ rank-one reflexive, (10) holds over the fraction field and then on the torsion-free module $B$. It therefore holds in every central quotient of this original algebra, even when the quotient bimodule has torsion. One must retain that central quotient; replacing it by a newly computed endomorphism algebra over a nonreduced ring is a different operation.

Choose a fixed locally free presentation on $Z$,

$$
P_1\longrightarrow P_0\longrightarrow B\longrightarrow0.
$$

Such a right presentation exists by taking successive surjections from finite sums of sufficiently negative powers of a very ample line bundle. Put

$$
C_i=P_i^\vee\otimes_{\mathcal R}F,\qquad
d_F:C_0\longrightarrow C_1.
$$

Both $C_i$ are flat over $T$. The presentation gives

$$
\ker(d_F)=\mathcal Hom_{\mathcal R}(B,F).
\tag{11}
$$

The purpose of $C_0$ is not to assume that (11) commutes with base change. After any base change $T'\to T$, the same presentation instead computes the fresh kernel
$\mathcal Hom_{\mathcal R_{T'}}(B_{T'},F_{T'})$.

There is a canonical morphism

$$
u:D\otimes_{\mathcal R}F\longrightarrow C_0,
\qquad
u(d\otimes f)(p)=\langle\bar p,d\rangle f,
\tag{12}
$$

where $\bar p$ is the image of $p\in P_0$ in $B$. Its composition with $d_F$ is zero.

Take the relative Quot scheme of $C_0$ with quotient Hilbert polynomial $P_{C_0}-P_{M_1}$, where $P_{M_1}$ is prescribed. Denote its universal exact sequence by

$$
0\longrightarrow M_1\longrightarrow C_0
\xrightarrow{q}Q\longrightarrow0.
$$

Since $C_0$ and $Q$ are flat over the parameter scheme, $M_1$ is flat and this sequence remains exact after arbitrary base change. Impose the two equations

$$
d_F|_{M_1}=0,\qquad q\circ u=0.
\tag{13}
$$

They define a closed subscheme. For the first equation, the source and target are flat bounded coherent families, so after a sufficiently large twist the equation is the vanishing of a map of vector bundles of global sections. For the second, $D\otimes F$ need not be flat. Choose a locally free surjection $L\to D$. The equation is equivalent to the vanishing of the composite from $L\otimes F$, which is flat, and the same argument applies. Thus the parameter scheme defined by (13) is projective over $T$.

For every one of its families, (11)–(13) give

$$
\operatorname{im}(D\otimes F)\subset
M_1\subset\mathcal Hom_{\mathcal R}(B,F)
\tag{14}
$$

with these inclusions interpreted freshly after each base change. Define an $\mathcal A$-action on $M=F\oplus M_1$ by the ordinary diagonal $\mathcal R$-actions and

$$
b\cdot h=h(b),\qquad
(d\cdot f)(b)=\langle b,d\rangle f.
\tag{15}
$$

The second condition of (13) makes $d\cdot f$ land in $M_1$. The product relation on $F$ follows directly from evaluation. For the other product relation, evaluate at $b'\in B$:

$$
\bigl(d\cdot(b\cdot h)\bigr)(b')
=\langle b',d\rangle h(b)
=\langle b,d\rangle h(b'),
$$

where the second equality is (10) followed by the $\mathcal R$-linear map $h$. This is the required scalar action of the product $db$ on $M_1$. The remaining relations are diagonal linearity and the unit relations. Since $A_{11}=\mathcal R$, no extra invariance condition on $M_1$ is missing.

The resulting module has $e_0M=F$ and embeds in the coinduced module by the identity on $F$ and the inclusion in (14). It is therefore cogenerated, equivalently $\operatorname{Hom}(S,M_t)=0$ on every geometric fiber.

Conversely, take any flat cogenerated $\mathcal A$-module family with corner identified with $F$. Its evaluation action gives

$$
M_1\longrightarrow
\mathcal Hom_{\mathcal R}(B,F)
\longrightarrow C_0.
$$

On every geometric fiber this is injective, because the fiber is cogenerated. Both $M_1$ and $C_0$ are flat over the base. The fiberwise injectivity criterion therefore makes the morphism injective with flat cokernel. It defines a point of the indicated relative Quot scheme, and its action relations give (13). These constructions are mutually inverse and compatible with arbitrary base change.

An automorphism of a cogenerated module that is the identity on its corner is the identity: its map to coinduction is injective and natural. Hence the scheme represents the completion functor with corner identification. We have proved

$$
\boxed{\text{Fixed-class cogenerated completions are projective over every flat corner family.}}
\tag{16}
$$

The construction resolves the failure in (9) by working in the flat ambient family $C_0$ and imposing the kernel equation, rather than specializing a previously formed Hom sheaf. Both adjacent completion functors are now available in families. Their additional positive-rank chamber conditions, the operational framing conditions, and the full wall/master interpolation still require their stated comparisons.
