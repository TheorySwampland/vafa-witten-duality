# Reflexive pushforward and the big-nef Higgs bound

Date: 2026-11-15. Status: new exact blowdown comparison and its elliptic consequence, awaiting independent review. This note does not assume that a canonical-valued Higgs field descends to the ordinary pushforward.

## Result

Let $p:Y\to X$ blow up a point $x$ of a smooth projective surface, let $C$ be the exceptional curve, and let $H=p^*H_0$ for an ample divisor $H_0$ on $X$. Suppose that $F$ is a rank-$r$ torsion-free sheaf with a $\mu_H$-semistable Higgs field

$$
\phi:F\longrightarrow F\otimes K_Y.
$$

Use the unnormalized integral discriminant

$$
\Delta(F)=2r c_2(F)-(r-1)c_1(F)^2.
$$

Then $G=(p_*F)^{\vee\vee}$ is locally free and carries a $\mu_{H_0}$-semistable $K_X$-valued Higgs field. Moreover,

$$
\boxed{\Delta(F)\ge\Delta(G).}
\tag{1}
$$

More precisely, tensor $F$ by a power of $\mathcal O_Y(C)$ so that

$$
c_1(F)=p^*c_1(G)+kC,\qquad 0\le k<r.
$$

For this normalized sheaf, put

$$
L=\operatorname{length}(G/p_*F)
+\operatorname{length}(R^1p_*F).
$$

There is an exact identity

$$
\boxed{\Delta(F)-\Delta(G)=2rL+k(r-k).}
\tag{2}
$$

Applying the ample Higgs estimate from [the discriminant note](higgs-bound.md) on $X$ proves

$$
\boxed{\Delta(F)\ge
k(r-k)-\frac{r^2(r^2-1)}{12}
\frac{\max\{K_XH_0,0\}^2}{H_0^2}.}
\tag{3}
$$

The discriminant denoted $\Delta$ in that earlier note is the normalized quantity obtained by dividing the present one by $2r^2$.

## Extending the Higgs field

The sheaf $p_*F$ is torsion-free. Indeed, a nonzero local function on $X$ pulls back to a nonzero function on the integral surface $Y$, so it cannot annihilate a nonzero section of $F$. Since $X$ is a smooth surface, its reflexive hull $G$ is a vector bundle, and $G/p_*F$ has finite length.

Double dualizing $\phi$ gives a morphism

$$
F^{\vee\vee}\longrightarrow F^{\vee\vee}\otimes K_Y.
$$

Over $Y\setminus C\cong X\setminus\{x\}$, this identifies with a morphism

$$
G\longrightarrow G\otimes K_X.
$$

The sheaf $\mathcal Hom_X(G,G\otimes K_X)$ is locally free. Hartogs extension across the codimension-two point therefore extends this morphism uniquely to

$$
\psi:G\longrightarrow G\otimes K_X.
\tag{4}
$$

Trace-free fields remain trace-free, since their trace vanishes on the dense open subset. The construction also preserves nilpotence if it is present, although nilpotence is not needed for the discriminant comparison.

This is a construction on the **reflexive hull**. A Higgs field on $F$ need not induce a map $p_*F\to p_*F\otimes K_X$. The explicit failure involving $I_x\oplus I_y$ in [the operational wall note](operational-blowup-wall.md) is consistent with (4): the reflexive hull removes precisely the point condition that obstructs ordinary descent.

## Semistability of the reflexive pushforward

The decomposition of the Picard group under blowup gives

$$
c_1(F)=p^*c_1(G)+aC
$$

for an integer $a$. Hence $\mu_H(F)=\mu_{H_0}(G)$.

Suppose $A\subset G$ is a saturated $\psi$-invariant subsheaf with $0<\operatorname{rk}A<r$. Identify the function fields of $X$ and $Y$, and let $W=A\otimes K(X)$ be the resulting invariant generic subspace of $F\otimes K(Y)$. Define

$$
\widetilde A=F\cap W\subset F\otimes K(Y).
\tag{5}
$$

This is the coherent saturated subsheaf of $F$ with generic fiber $W$. One can construct it locally as the kernel of the map from $F$ to its generic quotient by $W$; Noetherianity gives coherence. Its quotient in $F$ is torsion-free.

The induced morphism

$$
\widetilde A\longrightarrow(F/\widetilde A)\otimes K_Y
$$

vanishes at the generic point because $W$ is $\psi$-invariant. Its target is torsion-free, so the morphism is zero everywhere. Thus $\widetilde A$ is $\phi$-invariant.

Away from $C$, the sheaf $\widetilde A$ is the saturation of the intersection of $A$ with $p_*F$ under the identification with $Y\setminus C$. Since $G/p_*F$ is zero-dimensional, this changes no divisorial first Chern class away from $C$. Consequently

$$
c_1(\widetilde A)=p^*c_1(A)+bC
$$

for some integer $b$, and

$$
\mu_H(\widetilde A)=\mu_{H_0}(A).
$$

The assumed Higgs semistability of $F$ now gives

$$
\mu_{H_0}(A)=\mu_H(\widetilde A)
\le\mu_H(F)=\mu_{H_0}(G).
$$

Testing saturated invariant subsheaves suffices: saturation preserves Higgs invariance by the same generic-vanishing argument. Therefore $(G,\psi)$ is $\mu_{H_0}$-semistable.

## Exact discriminant comparison

Tensoring $F$ by $\mathcal O_Y(mC)$ preserves its discriminant and its $\mu_H$-Higgs semistability, because $CH=0$. It also leaves the reflexive pushforward $G$ unchanged: the two reflexive bundles agree away from $x$. The integer $a$ in its first Chern class changes by $rm$. Thus normalize it to the unique residue $k$ with $0\le k<r$, and continue to write $F$ for the normalized sheaf.

The higher direct image $R^1p_*F$ is supported at $x$ and has finite length. There are no higher direct images because the fibers have dimension at most one. Leray therefore gives

$$
\chi(G)-\chi(F)
=\operatorname{length}(G/p_*F)
+\operatorname{length}(R^1p_*F)=L.
\tag{6}
$$

On the other hand,

$$
K_Y=p^*K_X+C,\quad C^2=-1,\quad
\chi(\mathcal O_Y)=\chi(\mathcal O_X),
$$

so surface Riemann–Roch yields

$$
L=c_2(F)-c_2(G)+\frac{k(k-1)}2.
\tag{7}
$$

Substituting (7) into the discriminant difference gives

$$
\begin{aligned}
\Delta(F)-\Delta(G)
&=2r\bigl(c_2(F)-c_2(G)\bigr)+(r-1)k^2\\
&=2rL-rk(k-1)+(r-1)k^2\\
&=2rL+k(r-k).
\end{aligned}
$$

Both terms in the last expression are nonnegative, proving (1)–(2). Applying the established ample-polarization Higgs bound to $(G,\psi)$ proves (3). No Bogomolov theorem for a nef polarization is required separately.

## Elliptic consequence

Let $X=E(n)$ be a sectioned relatively minimal elliptic surface with integral fibers, $n\ge3$, with section $B$ and fiber $F_0$. Thus

$$
B^2=-n,\qquad BF_0=1,\qquad
K_X=(n-2)F_0.
$$

Choose an integer $\beta>n$ and $H_0=B+\beta F_0$. This is ample: it has positive intersection with $B$, with every other horizontal curve, and with each integral fiber, and its square is positive. Then

$$
H_0^2=2\beta-n,\qquad K_XH_0=n-2.
$$

For rank two, (3) becomes

$$
\Delta(F)\ge k(2-k)-\frac{(n-2)^2}{2\beta-n},
\qquad k\in\{0,1\}.
\tag{8}
$$

Choose $\beta$ further so that

$$
2\beta-n>(n-2)^2.
$$

Since $\Delta(F)$ is an integer, (8) proves the all-height statement

$$
\boxed{\Delta(F)\ge0\qquad(n\ge3).}
\tag{9}
$$

For odd normalized exceptional coefficient $k=1$, the stronger conclusion is $\Delta(F)\ge1$. These conclusions hold for every rank-two torsion-free $K_Y$-Higgs sheaf that is slope-semistable for the chosen big and nef pullback polarization, without a restriction on $c_1(F)H$. They remove the special $K_XH_0=1$ assumption used in the earlier $E(3)$ argument, while leaving the module-stability and master-space compatibility questions separate.
