# Elliptic translation and flux cancellation

Date: 2026-11-15. Status: new deduction using the inherited finite-coefficient comparison lemma, the current polarization result, and a sourced Mordell–Weil action; awaiting independent review. No S-duality identity is assumed.

The nonalgebraic fluxes of fiber degree zero cancel from the PSU sum when the electric class has nonzero fiber degree modulo the prime rank. The argument uses a nearby algebraic section and a genuine automorphism, followed by coefficientwise transport. It does not assume that virtual counts are invariants of arbitrary lattice isometries.

## Result

Let $X=E(n)$, $n\geq3$, be an elliptic surface over $\mathbb P^1$ with section $B$, no multiple or reducible fibers, and $j$-invariant not identically zero, in the setting of [the explicit-formula note](explicit-formula.md). In particular

$$
B^2=-n,\qquad BF=1,\qquad F^2=0,\qquad K_X=(n-2)F.
$$

Let $r$ be prime. If $w\in H^2(X,\mu_r)$ has nontrivial Brauer class and $wF=0\pmod r$, then

$$
\boxed{z_{w+F}(q)=z_w(q).}
\tag{1}
$$

Equality means equality of every coefficient with the problem's normalized exponent. It neither asserts nor needs convergence of either individual series. Since $F$ is algebraic, all $w+jF$ have the same nontrivial Brauer class. Since $F$ is primitive, this orbit has length $r$.

Consequently, for every algebraic electric class $c$ with $cF\neq0\pmod r$,

$$
\boxed{
\sum_{\substack{w\notin A\\wF=0}}
\exp\!\left(\frac{2\pi i\,cw}{r}\right)z_w(q)=0,
\qquad A=\operatorname{NS}(X)/r\operatorname{NS}(X).
}
\tag{2}
$$

The finite orbit sum of Fourier weights is a nontrivial geometric series in an $r$-th root of unity. Formula (2) is therefore a formal coefficientwise cancellation, with no exchange of infinite limits.

## Lattice and nearby algebraic class

The rank-two lattice $U_B=\langle B,F\rangle$ has determinant $-1$, hence splits integrally:

$$
L=H^2(X,\mathbb Z)=U_B\mathbin\perp T.
$$

The lattice $T$ is unimodular and even. Evenness follows from Wu's identity and $K_X=(n-2)F$: a class orthogonal to $F$ has even square. Write

$$
w=dF+t\quad\text{in }L/rL,\qquad t\in T/rT.
$$

There is no $B$ component because $wF=0$. Nontrivial Brauer class forces $t\neq0$, since the fiber line is algebraic. Perfection of the pairing on $T/rT$ gives $u\in T/rT$ with

$$
t\cdot u=1\pmod r.
$$

Use a local projective family of elliptic surfaces retaining the section and fiber classes. The elliptic example in [van Bree–Gholampour–Jiang–Kool, §5.1](../input/arxiv-2308.02288v2/source/main.tex), immediately before Proposition 5.3, establishes the required Noether–Lefschetz submersion under the hypotheses above, using Cox's Proposition 1.18. Proposition 5.3 then makes the Brauer class of the auxiliary flux $u$ trivial in every sufficiently small analytic neighborhood. Thus, arbitrarily close to the starting surface, there is an algebraic integral class $a_0$ reducing to $u$.

Project $a_0$ integrally to $T$ along $U_B$. Since $B,F$ remain algebraic, the result $a$ remains algebraic. Since $u$ lies in $T/rT$, the subtracted $U_B$ component is divisible by $r$, so

$$
aB=aF=0,\qquad a\bmod r=u,\qquad wa=1\pmod r.
$$

No assertion about Picard rank three or primitivity of $a$ is required. This point is useful: the cited density theorem supplies an algebraic congruence lift, but does not itself guarantee that the Picard rank rises by exactly one.

## Section from Riemann–Roch

On the nearby surface define the integral algebraic divisor class

$$
D=B+a-\frac{a^2}{2}F.
$$

The lattice $T$ is even, so this is integral. Directly,

$$
DF=1,\qquad D^2=-n,\qquad DK_X=n-2,
$$

and Riemann–Roch gives

$$
\chi(\mathcal O_X(D))=n+\frac{-n-(n-2)}2=1.
$$

The divisor $K_X-D$ has fiber degree $-1$, so it cannot be effective because $F$ is nef. Thus $h^2(\mathcal O_X(D))=0$, and $h^0\geq1$. An effective divisor of fiber degree one has one horizontal component of degree one and a vertical remainder. The horizontal component is a section: its normalization has degree one over the smooth base, and the resulting map to the proper elliptic surface extends to a section. With no multiple or reducible fibers, the vertical remainder has class $mF$ for an integer $m\geq0$.

Every section has square $-n$ by adjunction. Therefore writing $D=S+mF$ gives

$$
-n=D^2=S^2+2m=-n+2m,
$$

so $m=0$. The class $D$ is represented by an actual section $S$.

## Translation action

Translate every smooth elliptic fiber by the section $S$, with $B$ as zero. This extends to a holomorphic automorphism of the relatively minimal elliptic surface. Its action on the full integral second homology is the Eichler transformation

$$
T_{F,a}(x)=x+(xF)a-(xa)F-\frac{a^2}{2}(xF)F.
\tag{3}
$$

An exact source for the action on full homology, rather than only the Néron–Severi lattice, is [Farb–Looijenga, arXiv:2403.15960v3, Proposition 3.6](https://arxiv.org/html/2403.15960v3#S3.SS3). Its §1.2 identifies holomorphic fiber translations as automorphisms; Proposition 3.6 describes the action of the corresponding smooth translation classes. In (3), the parameter is $a$ because $T_{F,a}(B)=B+a-a^2F/2=S$. Pullback uses the inverse transformation; that choice does not affect the conclusion below.

For the flux under consideration, $wF=0$ and $wa=1\pmod r$, so

$$
T_{F,a}(w)=w-F,\qquad T_{F,a}^{-1}(w)=w+F.
$$

In particular, a genuine automorphism exchanges the desired neighboring flux sectors on the comparison surface. The transformation preserves the intersection square and the normalized discriminant. It therefore preserves virtual dimension and the exponent of $q$ in the current problem.

## Finite coefficient transport

Fix a finite set of exponents to compare in $z_w$ and $z_{w+F}$. Their possible exponent classes agree: replacing an integral lift $\xi$ by $\xi+F$ changes the quadratic phase by $-(r-1)\xi F/r$, which is integral since $wF=0$. Equivalently, fix the corresponding finite list of normalized Chern characters $(r,0,-d_j)$ for each flux.

Use the [local slope and properness argument carried forward from the old unit](../../vafa-witten-s-duality/work/twisted-aggregate-route.md), simultaneously for $w$ and $w+F$. At the starting surface both Brauer classes are nontrivial, so prime-rank stability is automatic. After shrinking the neighborhood, the chosen relative moduli remain proper and every slope-semistable twisted sheaf with one of the chosen characters is slope-stable. The argument uses a finite set of possible equal-slope splitting vectors, bounded by Bogomolov's inequality and uniform Hodge negativity. Relative virtual-cycle compatibility then transports all the selected virtual Euler numbers.

Choose the auxiliary Noether–Lefschetz point from the preceding section inside this neighborhood. Also keep it in the open locus of irreducible fibers. The nearby comparison surface and its translating section may depend on the selected finite list. That is sufficient for coefficientwise equality.

There are two cases at the comparison point.

* If the transported Brauer class of $w$ is nontrivial, the two twisted moduli are stable for every polarization. The automorphism gives equality after pulling back the polarization, and automatic stability removes that dependence.
* If the transported Brauer class is trivial, so is that of $w+F$. The local slope lemma makes untwisting agree with ordinary slope-stable sheaves for the selected characters. Under the automorphism the polarization changes. Both fluxes remain outside $\langle F\rangle$: their nonzero $T/rT$ components are topologically unchanged. The proved all-prime vertical formula on $E(n)$ therefore gives zero vertical contribution in both sectors. The [polarization-independence result](stability.md) for the full VW invariant consequently gives polarization independence of these horizontal values. The ordinary normalized horizontal value is exactly the twisted virtual-Euler value at a Brauer-trivial fiber, with the sign $(-1)^{\operatorname{vd}}$ already absorbed in the current sector convention.

Thus the automorphism identifies every selected coefficient on the comparison surface, and relative virtual invariance transports the equality back. Since the finite list was arbitrary, this proves (1).

This use of a Brauer-trivial comparison point does not invoke a new generalized twisted VW invariant across a semistable wall. The finite list is kept slope-stable, and ordinary VW polarization independence is used only after untwisting at the comparison point. It also avoids an unsupported claim that all nontrivial Brauer classes remain nontrivial along a global monodromy path.

## Rank-two $E(3)$ consequence

For a very general $E(3)$ with $\operatorname{NS}(X)=\langle B,F\rangle$, the only algebraic fluxes of fiber degree zero are $0,F$. Formula (2), with $c=B$, cancels the entire nonalgebraic fiber-degree-zero contribution. The [odd-fiber evaluation](elliptic-twisted.md) supplies

$$
\sum_{wF=1}(-1)^{Bw}z_w
=-i\,2^{16}\eta((\tau+1)/2)^{-36}.
$$

The already evaluated vertical term is $V_0-V_F=-\tfrac14\eta(2\tau)^{-36}$. Consequently the geometric PSU function reduces formally to

$$
F_B=-\frac14\eta(2\tau)^{-36}
-i\,2^{16}\eta((\tau+1)/2)^{-36}
+I_0-I_F.
$$

The [concrete S-duality target](elliptic-target.md) for this electric sector is therefore reduced to

$$
\boxed{I_0=I_F.}
$$

These are the two generalized horizontal invariants in the fiber line. The translation argument cannot exchange their fluxes: every Eichler transformation fixing $F$ fixes both $0$ and $F$ individually. They require a separate geometric relation. In particular, cancellation of every nonalgebraic even-fiber flux does not by itself settle this elliptic S-duality example.

## Earlier monodromy route

[Lönne, *Monodromy groups of regular elliptic surfaces*, Theorem 8](https://arxiv.org/abs/math/0006231) supplies the actual full monodromy group fixing the canonical class and positive real spinor orientation. For surfaces without multiple fibers its proof uses projective double-cover families and changes of the marked section at special fibers. Thus the necessary Eichler transformations are genuine geometric monodromy, rather than hypothetical elements of the orthogonal group.

That group theorem alone does not identify the enumerative counts along every path: a Brauer class can become trivial at a section-changing junction. A source search found twisted pair constructions and general relative obstruction-theory deformation invariance, but no explicitly stated generalized Brauer-jump VW theorem covering the required situation. The nearby-section argument above resolves the transport problem coefficient by coefficient using the existing local stability lemma, and is the argument used for (1).
