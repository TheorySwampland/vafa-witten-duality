# Algebraic family of endomorphism covers

Date: 2026-11-15. Status: finite-stratification and support-map construction; awaiting independent review. This supplies the family step for the endomorphism-cover vanishing argument. It does not assert the pointwise spectral classification independently.

## Scope and input

Fix one Chern character and a non-algebraic rank-two flux of fiber degree zero on the very general elliptic $E(3)$. Let $M$ be its proper stable twisted-sheaf moduli space. Work with $M_{\mathrm{red}}$, which has the same topological Euler characteristic.

The pointwise input is that, for every object $E$ in this moduli space,

$$
A_E=f_*\mathcal End(E)
=\mathcal O_{\mathbb P^1}\oplus\mathcal O_{\mathbb P^1}(-d_E)
$$

as a trace-split rank-two algebra, with quadratic-field generic fiber. Its associated double cover is integral. These are hypotheses from the geometric argument, not consequences of boundedness alone.

The fiber-degree-zero restriction matters. The previously evaluated non-algebraic odd-fiber-degree sectors have generic endomorphism algebra of rank one and nonzero eta-series counts; the present construction does not apply to them.

## Finite bound for the cover degree

A universal twisted sheaf exists on the moduli gerbe, or étale locally on $M$. Its derived endomorphism complex has weight zero and descends: twisting a local universal family by a line bundle from the parameter space leaves its endomorphism complex canonically unchanged.

First restrict to a smooth integral locally closed subset $S\subset M_{\mathrm{red}}$. On $\mathbb P^1\times S$ form

$$
\mathcal K_S
=R(f\times\mathrm{id}_S)_*
R\mathcal Hom(\mathcal E_S,\mathcal E_S).
$$

It is bounded coherent, and is perfect on the smooth base $\mathbb P^1\times S$. Derived base change gives

$$
L i_s^*\mathcal K_S
=Rf_*R\mathcal Hom(E_s,E_s).
\tag{1}
$$

The right side has no negative cohomology. Since both internal derived Hom and the proper pushforward have no negative cohomology here,

$$
\mathcal H^0(Rf_*R\mathcal Hom(E_s,E_s))
=f_*\mathcal End(E_s)=A_{E_s}.
\tag{2}
$$

There are only finitely many nonzero coherent sheaves $\mathcal H^j(\mathcal K_S)$. Apply [generic flatness](https://stacks.math.columbia.edu/tag/0529) to all of them and shrink to a common dense open $U\subset S$. The base-change spectral sequence then has no higher Tor terms, so

$$
\mathcal H^0(\mathcal K_S)|_{\mathbb P^1\times\{s\}}
\cong A_{E_s}
\qquad(s\in U).
$$

The left side is flat over $U$, and every fiber is a rank-two vector bundle on $\mathbb P^1$. The fiberwise criterion for flatness, followed by finite presentation, makes $\mathcal H^0(\mathcal K_S)|_{\mathbb P^1\times U}$ a rank-two vector bundle on the whole product. Its algebra structure and trace splitting are compatible with base change. Thus

$$
\mathcal H^0(\mathcal K_S)|_{\mathbb P^1\times U}
=\mathcal O\oplus\mathcal L_U
$$

with $\mathcal L_U$ a line bundle. The fiber degree of $\mathcal L_U$ is locally constant, by the constant Hilbert polynomial of a flat projective family. Therefore $d_{E_s}$ is constant on each connected component of $U$.

Apply this construction to dense smooth opens of the finitely many irreducible components of the remaining reduced closed subset of $M$. Removing these opens strictly lowers its dimension. Repeating gives a finite locally closed stratification, because the recursion has finite branching and depth at most $\dim M+1$. The integers $d_E$ therefore take only finitely many values:

$$
d_E\le D(M).
\tag{3}
$$

This is a per-charge bound. No uniform bound across all second Chern classes is required.

The argument does not use the incorrect assertion that an increasing sequence of closed subsets must stabilize in a Noetherian space. The technical flattening strata are used only to prove finiteness of $d_E$; they need not be preserved by any later Picard-group action.

## The intrinsic degree stratum

Define

$$
h_k(E)=\dim\operatorname{Hom}(E,E(kF))_0.
$$

The assumed algebra splitting gives

$$
h_k(E)=\max\{k-d_E+1,0\}.
$$

Consequently the reduced subspace

$$
M_d=
\{h_{d-1}=0\}\cap\{h_d\ge1\}
$$

is locally closed by upper semicontinuity, and $h_d=1$ everywhere on it. By (3), the finitely many $M_d$ partition $M_{\mathrm{red}}$. Unlike the auxiliary flattening pieces, these intrinsic strata can be used for the group action.

On $M_d$, let

$$
\mathscr H_d=
\mathcal H^0 R\pi_*
R\mathcal Hom(\mathcal E,\mathcal E(dF))_0.
$$

This is a line bundle and commutes with base change. An elementary local explanation is useful: the perfect complex has no negative fiber cohomology, so locally it may be represented by a finite complex of vector bundles beginning in degree zero. Its degree-zero kernel has constant dimension one. On the reduced stratum, the corresponding matrix has constant rank, making that kernel a line subbundle and giving base change. No flatness assertion for all higher pushforwards is needed at this stage.

## Algebraic support morphism

The universal trace-free map represented by $\mathscr H_d$ has a square. Its scalar part defines

$$
\mathscr H_d^{\otimes2}
\longrightarrow
H^0(\mathbb P^1,\mathcal O(2d))\otimes\mathcal O_{M_d},
\qquad
\phi\otimes\phi\longmapsto \tfrac12\operatorname{tr}(\phi^2).
\tag{4}
$$

Using the trace of the square avoids any separate extension argument for determinants of a torsion-free family. On the locally free locus, Cayley–Hamilton says $\phi^2=\frac12\operatorname{tr}(\phi^2)\mathrm{id}$, and the identity extends over $X$ by torsion-freeness.

The quadratic-field hypothesis makes (4) nonzero on every geometric fiber. It is therefore a line subbundle inclusion and gives a morphism

$$
\boxed{
s_d:M_d\longrightarrow
\mathbb P H^0(\mathbb P^1,\mathcal O(2d)).
}
\tag{5}
$$

Its value records the cover up to rescaling its trace-free generator. The image consists of sections defining integral double covers. The finite union of these morphisms is the required algebraic support map on a finite stratification.

## Fixed-cover marking is a two-torsor

Fix a point $[q]$ of the target and choose one nonzero representative $q$. On the fiber $M_{d,[q]}$, equation (4) identifies $\mathscr H_d^{\otimes2}$ with the trivial line generated by $q$. The space of normalized generators satisfying

$$
\phi^2=q\,\mathrm{id}
$$

is therefore a finite étale $\mu_2$-torsor

$$
\widetilde M_{d,q}\longrightarrow M_{d,[q]}.
\tag{6}
$$

It has degree two, even if it is disconnected. The two markings are not identified by automorphisms of $E$: stability gives $\operatorname{Aut}(E)=\mathbb C^*$, whose conjugation action on $\phi$ is trivial.

Equivalently, (6) is the space of algebra isomorphisms between

$$
A_q=\mathcal O\oplus\mathcal O(-d),\qquad u^2=q,
$$

and $A_E$. This interpretation identifies the normalized marked fiber with the corresponding module moduli over the fixed cover. Its automorphisms as an algebra over $\mathbb P^1$ are exactly $u\mapsto\pm u$.

Thus, once the fixed-cover Picard action and stabilizer statement are established, they apply to the marked fiber with no residual scalar-generator ambiguity. In particular,

$$
\chi_c(\widetilde M_{d,q})
=2\chi_c(M_{d,[q]}).
\tag{7}
$$

The intrinsic degree $d$ and the algebra $A_E$ must be shown to be preserved by that action. It is not necessary for the auxiliary flattening stratification to be preserved.

## Euler descent

Suppose the separate fixed-cover argument proves $\chi_c(\widetilde M_{d,q})=0$ for every cover in (5). Equation (7) then gives $\chi_c(M_{d,[q]})=0$. Constructible Euler integration along the finite-type morphism $s_d$ yields $\chi_c(M_d)=0$, even though the individual degree strata and fibers need not be proper.

There are only finitely many degrees, so additivity gives

$$
\chi(M)=\chi_c(M)=\sum_d\chi_c(M_d)=0.
$$

If the pointwise obstruction calculation also makes $M$ smooth of its virtual dimension, this is its virtual Euler number. The family argument therefore supplies exactly the passage from fixed-cover vanishing to vanishing of one entire coefficient. Repeating it for each fixed charge is legitimate without a uniform cover-degree bound for the infinite series.
