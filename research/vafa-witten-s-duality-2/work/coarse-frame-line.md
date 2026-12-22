# The coarse frame linearization

Date: 2026-11-15. Status: an explicit ample linearization on the projective corner-pair compactification, awaiting independent review. This settles its vertex-zero frame condition; the later exceptional and flag perturbation is separate.

## Result

Let $Z$ be the projective truncated Rees scheme, fix a target Hilbert polynomial $h$, and choose $n$ so large that every semistable target $F$ is $n$-regular. Put $a=h(n)$ and $\dim V_0=a$. Let $Q_1$ be the fixed coherent corner framing source, and consider the projective fine moduli scheme $B$ of small-parameter stable pairs

$$
\rho=(\rho_0,\rho_1):
\bigl(\mathcal O_Z(-n)\otimes V_0\bigr)
\oplus(Q_1\otimes V_1)\longrightarrow F.
$$

Its projectivity and universal family follow from [the coherent-source pair theorem](pushout-pair-source.md). Write

$$
\pi:B\longrightarrow M_Z(h)
$$

for the morphism to the coarse Gieseker moduli scheme obtained by forgetting the pair. Every target is semistable. Let $\mathcal F$ be the universal target and

$$
D_t=\det p_*\mathcal F(t)
$$

for sufficiently large $t$. In particular, $W_0=p_*\mathcal F(n)$ is a vector bundle of rank $a$.

The source-change group $G=\operatorname{GL}(V_0)\times\operatorname{GL}(V_1)$ acts by precomposition with the inverse. The universal family gives its natural linearizations. Define

$$
\mathcal D=D_n\otimes(\det V_0)^{-1}.
$$

For an ample line bundle $A$ on $M_Z(h)$ and sufficiently large $N$, the naturally linearized line

$$
\boxed{\mathcal L_{\mathrm{coarse}}
=\pi^*A^N\otimes\mathcal D}
\tag{1}
$$

is ample and has precisely the semistable locus

$$
\boxed{
B^{ss}(\mathcal L_{\mathrm{coarse}})
=\{\,\rho_0:V_0\overset{\sim}{\longrightarrow}H^0(F(n))\,\}.
}
\tag{2}
$$

The base factor is given the trivial $G$-linearization. Formula (2) allows arbitrary $\rho_1$, including zero. It is a coarse boundary linearization, not a stable linearization for the full flag problem.

## Relative positivity of the determinant line

Relative ampleness of $D_n$ must be proved globally; positivity on a fixed stable-sheaf fiber alone would not suffice. It follows from the actual pair GIT polarization.

In [Yijie Lin's construction](source/lin-2006.16530v5/README.md), choose an internal framing twist $m$, a larger determinant twist $\ell$, and let $a_m=h(m)$. On the projective parameter space before quotient, the universal pair target is

$$
\mathcal F=\widetilde{\mathcal F}\otimes\mathcal O_{\mathbb P}(1),
$$

where $\widetilde{\mathcal F}$ is the Quot universal sheaf. The internal framing identifies $p_*\widetilde{\mathcal F}(m)$ with a fixed vector space $W$ of dimension $a_m$. Hence

$$
D_m=(\det W)\otimes\mathcal O_{\mathbb P}(a_m),
\qquad
D_\ell=\det p_*\widetilde{\mathcal F}(\ell)
\otimes\mathcal O_{\mathbb P}(h(\ell)).
\tag{3}
$$

The pair GIT polarization is

$$
\mathcal O_{\mathbb P}(n_1)\otimes
\bigl(\det p_*\widetilde{\mathcal F}(\ell)\bigr)^{n_2},
\qquad n_1,n_2>0.
$$

After a positive power it descends to an ample line $L_{\mathrm{pair}}$ on $B$. The balanced determinant line

$$
D_\ell^{a_m}\otimes D_m^{-h(\ell)}
$$

is pulled back from the ordinary sheaf moduli. Denote its descended line by $L_{\mathrm{sheaf}}$. Formula (3) gives, after clearing the descent power,

$$
L_{\mathrm{pair}}^{a_m}
\cong
\pi^*L_{\mathrm{sheaf}}^{n_2}\otimes D_m^{n_1}.
\tag{4}
$$

The constant determinant of the internal framing space is trivial for the internal special-linear quotient. Formula (4) proves that $D_m$ is $\pi$-ample.

To replace the internal twist $m$ by the prescribed frame twist $n$, consider

$$
D_n^{h(m)}\otimes D_m^{-h(n)}.
\tag{5}
$$

This also descends to the coarse sheaf moduli. Indeed, at a polystable sheaf with stable factors $F_i$, each factor has the same reduced Hilbert polynomial as the total sheaf. The stabilizer character on (5) has exponent

$$
h(m)P_{F_i}(n)-h(n)P_{F_i}(m)=0
$$

on every multiplicity-space general linear group. The GIT descent criterion therefore applies, after a harmless positive power if necessary. Thus (5) is pulled back from $M_Z(h)$. Since $h(m),h(n)>0$, relative ampleness of $D_m$ implies relative ampleness of $D_n$.

Twisting by the source character does not change the underlying line bundle. Standard relative ampleness now gives ampleness of (1) for $N\gg0$. This argument does not require the coherent source $Q_1$ to be locally free or its Hom sheaf to be flat.

## Exact semistable locus

Taking the determinant of the universal map $\rho_0:V_0\otimes\mathcal O_B\to W_0$ gives an invariant section

$$
s_0=\det\rho_0\in H^0(B,\mathcal D).
\tag{6}
$$

It is invariant because the source and universal-target linearizations make $\rho_0$ equivariant. The common scalar subgroup of $G$ acts trivially on $\mathcal D$: the weight $a$ of the universal target determinant cancels the weight $-a$ of $(\det V_0)^{-1}$.

Suppose $s_0(b)\ne0$. Choose $N$ large enough that $A^N$ is globally generated, and a section $t$ of $A^N$ nonzero at $\pi(b)$. Then

$$
\pi^*t\cdot s_0
$$

is an invariant section of the ample line (1), nonzero at $b$. Hence $b$ is GIT semistable.

Conversely, suppose $K=\ker\rho_0$ is nonzero. Choose a complement to $K$ in $V_0$. The subgroup $\operatorname{GL}(K)$ acting on $K$ and trivially on that complement and on $V_1$ fixes the pair itself: $\rho_0$ kills $K$ and $\rho_1$ is unchanged. Its induced action on the universal target at this point is the identity. It therefore acts on the fiber of (1) by the nontrivial character

$$
(\det K)^{-1}.
$$

A semistable point cannot have such a stabilizer character: every invariant section of a positive power must vanish there. Equivalently, scaling $K$ and using the inverse one-parameter subgroup gives the two opposite nonzero Hilbert–Mumford weights. The point is unstable. Since $\dim V_0=\operatorname{rank}W_0$, injectivity is equivalent to the isomorphism in (2), completing the proof.

This argument uses the universal map and its kernel directly. It does not replace actual sheaf filtrations by arbitrary truncated section-space subrepresentations.

## Role in the full parameter space

Over the open locus (2), the map $\rho_0$ gives the usual full frame of $H^0(F(n))$. The sheaf $F$ is already Gieseker semistable by the choice of the small-parameter pair base. Thus this is precisely the coarse sheaf-frame condition needed before applying the exceptional saturation and flag calculations.

The coarse quotient itself is the ordinary sheaf moduli scheme. Let $U_0$ be the usual semistable sheaf parameter scheme with a full $V_0$-frame, and put $U=B^{ss}(\mathcal L_{\mathrm{coarse}})$. Forgetting $\rho_1$ gives an affine linear cone $U\to U_0$ representing

$$
\operatorname{Hom}(Q_1\otimes V_1,F).
$$

This statement does not require that the Hom sheaf be locally free. Choose a fixed presentation of $Q_1$ by sums of sufficiently negative line bundles. Hom from its first two terms into the bounded flat family $F$ gives vector bundles after pushforward, and the desired Hom functor is the closed kernel cone of their map. This is compatible with arbitrary parameter base change.

The center of $\operatorname{GL}(V_1)$ scales the cone coordinate with nonzero weight. Its invariant algebra is exactly $\mathcal O_{U_0}$, and taking the full $\operatorname{GL}(V_1)$ invariants gives the same algebra. Consequently $U\to U_0$ is its affine good quotient. The subsequent $\operatorname{GL}(V_0)$ quotient is the ordinary Simpson quotient $U_0\to M_Z(h)$. The two source groups commute, so their composition identifies the coarse quotient in (2) with $M_Z(h)$.

The coarse line does not retain the second framing. For example, when $V_1\ne0$, scaling $V_1$ gives a degeneration $\rho_1\to0$ with $\rho_0$ unchanged, entirely inside (2). The closed limit has a $\operatorname{GL}(V_1)$ stabilizer, on which the coarse line has zero character. Therefore one must add the later exceptional and flag linearizations to obtain the intended stable auxiliary objects.

If a flag is added, a kernel subgroup need no longer fix the flag. Its one-parameter subgroup still fixes the underlying pair and module lift, because an $Ae_0$-source map is determined by its corner. The coarse weight on this subgroup is the nonzero integer $\pm\dim K$. Flag weights, for fixed flag dimensions and fixed linearization, have a uniform finite bound for this subgroup, whose vector-space weights are only zero and one. A sufficiently high power of the coarse line therefore still excludes every rank-deficient $\rho_0$ after the bounded flag perturbation.

Identifying the remaining zero-coarse-weight filtrations and matching the exceptional/flag character is a separate step. Formula (1) provides an actual ample global line for that step, and (2) proves exactly which coarse frames survive.
