# A local Fulton combination at charge four

Date: 2026-11-15. Status: an exact filtered-extension incidence, a generic unfiltered formal model, and its Fulton calculation; awaiting independent review. The full coefficient $[q]I_0$ is still not evaluated.

This continues [the charge-four stratification](horizontal-charge-four.md) at the attachment of the punctual and Serre types. The detailed deformation calculation is in [the local-cone note](charge-four-local-cone.md).

## Exact filtered incidence

Let $Z$ consist of two distinct points on one smooth fiber and let $W$ consist of two disjoint points on distinct other fibers. Put $A=I_Z$, $B=I_W$. Allow $Z$ to move locally, and let $u=0$ denote the condition that its two points remain on the same fiber.

The canonical evaluation map

$$
H^0(K_X)\longrightarrow H^0(K_X|_Z)
$$

is a map of rank-two bundles. Its determinant has a simple zero along $u=0$. The relative Ext complex for extensions of $A$ by $B$ therefore has, after eliminating an invertible summand, the local presentation

$$
\left[\mathcal O x_0\oplus\mathcal O x_1
\xrightarrow{\ (x_0,x_1)\mapsto ux_1\ }\mathcal O\right].
$$

Consequently the projective scheme of nonzero filtered extensions is **exactly**

$$
Y=\{ux_1=0\}\subset\mathcal B\times\mathbb P^1.
\tag{1}
$$

The component $x_1=0$ is the punctual extension; the component $u=0$ contains the Serre extensions. Both occur with multiplicity one. This presentation does not assume formality of the full sheaf deformation algebra: it follows from the relative Ext complex defining filtered extensions.

For line-bundle-valued coordinates, let $D_u,D_x$ be the corresponding Cartier divisors on the smooth ambient space $\mathcal M$. Since (1) is Cartier,

$$
c_F(Y)=
\frac{c(T_{\mathcal M})}{1+D_u+D_x}
\cap\bigl([D_u]+[D_x]\bigr).
\tag{2}
$$

This is a genuine Fulton-class combination. It is not ordinary Euler inclusion–exclusion.

## Generic unfiltered attachment

Choose a nonzero punctual extension $x_0$ and set its projective coordinate to one. The local-cone note computes the two mixed obstructions involving the Serre smoothing parameter $t$:

$$
tu,\qquad tv,
$$

where $v$ separates the two source-kernel lines at the points of $Z$. The punctual family is smooth of dimension nine and the Serre family is smooth of dimension eight. Their tangent spaces meet cleanly in dimension seven and span the ten-dimensional deformation space.

These actual families can be straightened simultaneously in a smooth formal ambient space. The defining ideal of the full moduli is contained in $(tu,tv)$ because both families are present. Its two independent mixed quadratic generators have an invertible coefficient matrix relative to $tu,tv$. Complete-local Nakayama then gives equality of the ideals. Thus, at this generic nonsplit boundary point,

$$
\boxed{
\widehat{\mathcal O}_{M,E_0}
\simeq
\mathbb C[[z_1,\ldots,z_7,u,v,t]]/(tu,tv).
}
\tag{3}
$$

The seven $z_i$ are smooth parameters. This proves the formal model at the specified generic attachment; it does not assert the same model at point collisions, nodal support, coincident source kernels beyond this configuration, or additional canonical-evaluation rank drops.

The sheaf obstruction space has dimension three while (3) needs two equation generators. The third direction is therefore an excess obstruction. Adding the large-twist Joyce–Song section gives a smooth framing direction locally and retains this same normal model.

## Exact Segre and virtual-cycle identity

The Fulton calculation for the normal model can be done without guessing how to add the two components. Let $\mathcal M$ be smooth, let $t,u,v$ be sections of line bundles with first Chern classes $D,B,C$, and suppose their zero divisors meet transversely in the region under consideration. Let

$$
Z=Z(tu,tv),\qquad R=Z(u,v),\qquad D_t=Z(t).
$$

The ideal is $\mathcal I_Z=\mathcal O(-D_t)\mathcal I_R$. Blowing up $\mathcal I_Z$ is consequently the same as blowing up the regular codimension-two center $R$. If $E_R$ is the exceptional divisor, the total ideal divisor is $D_t+E_R$. The definition of the Segre class and the projective-bundle formula give

$$
\boxed{
s(Z,\mathcal M)
=\frac{D_t}{1+D}
+\frac{[R]}{(1+D)(1+D+B)(1+D+C)}.
}
\tag{4}
$$

For example, the second summand follows by pushing

$$
\frac{E_R}{(1+D)(1+D+E_R)}
$$

from the blowup. The two normal Chern roots of $R$ are $B,C$.

Suppose the obstruction bundle has equation summands with Chern roots $D+B,D+C$ and an excess line with first Chern class $h$. Siebert's formula, applied to (4), gives the virtual cycle of codimension three:

$$
\boxed{
[Z]^{\rm vir}
=j_{R*}\bigl(h\cap[R]\bigr)
+j_{D_t*}\bigl(h(D+B+C)\cap[D_t]\bigr).
}
\tag{5}
$$

The apparent intersection corrections cancel: the degree-three term $D\,B\,C$ from the first summand of (4) equals $D[R]$ and cancels its negative from the second summand. Formula (5) is the exact residual-intersection combination for this obstruction model.

This gives a concrete virtual-cycle expression to insert into the charge-four Euler integral. It avoids ordinary Euler additivity and does not replace the excess line by a trivial summand.

## Canonical line at the generic intersection

On the ordered generic intersection, write $s$ for the fiber of $Z$ and $a,b$ for the distinct fibers of the two points of $W$. The three distinct source-kernel lines can be normalized to $0,1,\infty$ by a unique projective linear transformation. This trivializes the adjoint source bundle on that ordered open set.

The local-to-global obstruction quotient then splits as

$$
\operatorname{Ob}\cong K_s\oplus K_a\oplus K_b,
$$

where $K_s$ means the pullback of $\mathcal O_{\mathbb P^1}(1)$ at the indicated base point. Because $a,b\ne s$, the nonvanishing determinant pairings of canonical evaluations identify $K_a$ and $K_b$ with $K_s^{-1}$.

The normal parameter lines at the intersection are

$$
t:\ K_s^{-1},\qquad
u:\ K_s^{2},\qquad
v:\ \mathcal O.
$$

The active equation lines are $K_s$ and $K_s^{-1}$, leaving excess line $K_s^{-1}$. Hence, **on this generic intersection**,

$$
D=-k_s,\qquad B=2k_s,\qquad C=0,\qquad h=-k_s.
$$

Substitution into (5) would make the punctual coefficient $h(D+B+C)=-k_s^2$ vanish and leave the Serre coefficient $-k_s$. To use that as a cycle identity on an entire component, these identifications must be extended through the relevant ambient neighborhood and glued with the exceptional configurations. Their restriction to the generic intersection alone does not prove that the full punctual contribution vanishes.

## What the calculation resolves

The two generic types are now joined by an explicit formal scheme and a calculated Segre class, rather than by an unspecified boundary correction. The next finite task is to globalize (5), account for the configurations excluded from (3), and pair with the horizontal Euler insertion.

The excluded loci are precisely where the existing Ext or canonical-evaluation ranks change: additional fiber coincidences involving $W$, point collision, nodal support, and degeneration of the three source-kernel lines. They can carry classes of the required degree and cannot be removed by density.

This distinction is consistent with [Yamada's analysis of sheaf singularities on elliptic surfaces](https://arxiv.org/html/1908.05027v3): a quadratic Kuranishi truncation is not generally enough in repeated-spectrum situations. Here the generic formal equality (3) uses the two actual smooth families and Nakayama; no blanket quadratic-formality theorem is imported for the excluded loci.
