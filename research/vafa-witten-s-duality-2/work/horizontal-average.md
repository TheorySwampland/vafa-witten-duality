# The remaining horizontal average on an elliptic surface

Date: 2026-11-15. Status: exact reduction using the current geometric sector evaluations and translation cancellation; awaiting independent review. The required equality of horizontal series remains unproved.

## Rationality reduction

Fix a prime $r$ and a very general $E(n)$, $n\ge3$, with the surface and polarization hypotheses of [the coprime-degree calculation](elliptic-coprime-degree.md). Thus $\operatorname{NS}(X)=\mathbb ZB\oplus\mathbb ZF$. Write $I_b=I_{bF}$ for the normalized generalized horizontal series, and put $\zeta=e^{2\pi i/r}$.

All $I_b$ have rational coefficients and the same exponent progression:

$$
I_b(q)=\sum_{N\in\mathbb Z}h_{b,N}q^{N-rn/2},
\qquad h_{b,N}\in\mathbb Q.
$$

Their determinant squares vanish, so neither the exponent nor its residue depends on $b$. The remaining average for electric class $B$ is

$$
\mathcal H_1=\sum_{b=0}^{r-1}\zeta^b I_b.
$$

For each exponent, a rational polynomial of degree at most $r-1$ vanishes at $\zeta$ if and only if it is a rational multiple of $\Phi_r(x)=1+x+\cdots+x^{r-1}$. Consequently

$$
\boxed{\mathcal H_1=0
\quad\Longleftrightarrow\quad I_0=I_1=\cdots=I_{r-1}.}
\tag{1}
$$

In particular, the complex-looking average is an exact rational coefficient comparison. If it vanishes, every nontrivial character average

$$
\mathcal H_d=\sum_{b=0}^{r-1}\zeta^{db}I_b,
\qquad d\neq0\pmod r,
$$

vanishes as well. This also follows by the cyclotomic Galois automorphisms $\zeta\mapsto\zeta^d$. The primality of $r$ is essential to this simple equivalence. Neither common value nor vanishing of the individual $I_b$ is needed in (1).

## Explicit formula for any electric class of nonzero fiber degree

Let $c\in\operatorname{NS}(X)$ satisfy $d=cF\neq0\pmod r$. Set

$$
s=(-1)^{(r-1)n},\qquad
Q(w)=-\frac{r-1}{2r}\xi^2\pmod1,\qquad
D_j=\eta((\tau+j)/r)^{-12n}.
$$

The quadratic form $Q$ has associated pairing $Q(u+v)-Q(u)-Q(v)=uv/r\pmod1$. The [complete coprime-sector formula](elliptic-coprime-degree.md) can be written

$$
z_w=\frac1r\sum_{j=0}^{r-1}(-1)^{jrn}e^{-2\pi i jQ(w)}D_j,
\qquad wF\neq0.
\tag{2}
$$

This is just its existing phase convention rearranged, since $n/2-\kappa(w)=r^2n/2+(r-1)\xi^2/2$. The factors $(-1)^{jrn}$ and the analytic eta phases must be kept together.

For $j=0$, the sum over $wF\neq0$ weighted by $\zeta^{cw}$ is zero: translation by $F$ preserves fiber degree and multiplies the weight by $\zeta^d$. For $j\neq0$, the same translation proves that the weighted quadratic sum over $wF=0$ is zero. Indeed $Q(F)=0$ and $Q(w+F)=Q(w)$ in that slice. Thus the quadratic sum over nonzero fiber degree equals the sum over the full lattice reduction $L/rL$.

Completing the square gives

$$
\sum_{w\in L/rL}e^{2\pi i(cw/r-jQ(w))}
=e^{2\pi i j^{-1}Q(c)}G_{-j},
\qquad
G_{-j}=\sum_w e^{-2\pi i jQ(w)}.
$$

For odd $r$, $j^{-1}$ is taken modulo $r$; $Q$ takes values in $\frac1r\mathbb Z/\mathbb Z$. For $r=2$, there is only $j=1$, so this notation introduces no ambiguity for the quarter-valued quadratic form.

The lattice $L$ is unimodular, of rank $12n-2$ and signature $(2n-1,10n-1)$, with determinant $-1$. For odd $r$, diagonalization over $\mathbb F_r$ and the ordinary one-dimensional Gauss sum give

$$
G_{-j}=\left(\frac{-1}{r}\right)\varepsilon_r^{12n-2}
r^{6n-1}=r^{6n-1},
$$

where $\varepsilon_r=1$ for $r\equiv1\pmod4$ and $\varepsilon_r=i$ for $r\equiv3\pmod4$. The scalar $-j/2$ contributes an even power of its Legendre symbol, and $12n-2\equiv2\pmod4$, so the two remaining signs cancel. For $r=2$, apply Milgram's formula to the even lattice $L(2)$: its signature is $-8n$, giving the same positive value $2^{6n-1}$.

Therefore the entire nonzero fiber-degree contribution is explicitly

$$
\mathcal A_c=r^{6n-2}\sum_{j=1}^{r-1}
(-1)^{jrn}e^{2\pi i j^{-1}Q(c)}D_j.
\tag{3}
$$

The nonalgebraic zero-degree contribution cancels by [section translation](elliptic-monodromy.md). The known vertical contribution is supported in the algebraic fiber line and gives $s\eta(r\tau)^{-12n}/r^2$ for every $d\neq0$. Hence the geometric PSU series is, coefficientwise,

$$
\boxed{F_c^{\mathrm{PSU}}
=\mathcal A_c+\frac{s}{r^2}\eta(r\tau)^{-12n}+\mathcal H_d.}
\tag{4}
$$

Only the last term remains unevaluated. Formula (4) is not used as a definition of that term.

A targeted phase check compared the known SU expression at $-1/\tau$ with (4) after setting its explicitly unknown remainder to zero. At $\tau=0.23+0.91i$, ranks $2,3,5$, and $n=3$, all $2+6+20$ electric residues of nonzero fiber degree gave relative residual below $8.3\times10^{-89}$ with 90-digit arithmetic and 1999 eta-product factors, using `uv run --with mpmath python`. This checks the finite Gauss and eta phases; it supplies no information about whether the geometric remainder vanishes.

## Scope of the equivalence

The [coprime-degree note](elliptic-coprime-degree.md) proves every nonzero projection of the electric family $B+\ell F$ and identifies its zero projection. It follows that the individual analytic S-identities throughout that family are equivalent to $\mathcal H_1=0$.

This extends to every algebraic electric class of nonzero fiber degree. Given such $c$, choose $\ell$ so that $Q(B+\ell F)=Q(c)$. For odd $r$, this is possible because the square of $B+\ell F$ runs through every residue modulo $r$. For $r=2$, Wu's identity gives $c^2\equiv n\pmod2$, and the two choices of $\ell$ cover the two possible residues modulo four. The evaluated SU formula depends only on this quadratic phase, as does $\mathcal A_c$ in (3). The vertical term in (4) is independent of the nonzero degree $d$.

If (1) holds, all $\mathcal H_d$ vanish. Thus $U_c$ and $F_c^{\mathrm{PSU}}$ equal the corresponding functions for $B+\ell F$, and inherit convergence, holomorphic continuation, and the exact S-transformation. Conversely, those conclusions for all nonzero-degree electric classes include the family already shown to require $\mathcal H_1=0$. We obtain the precise reduction

$$
\boxed{
\text{Every nonzero-fiber-degree electric identity on this }E(n)
\quad\Longleftrightarrow\quad I_0=\cdots=I_{r-1}.
}
\tag{5}
$$

Here an identity on the left includes its analytic clauses, and the equivalence uses all the current geometric comparisons. If the right side holds, the unknown common series cancels from each relevant PSU sum, so its own convergence is unnecessary for this implication. Necessity uses uniqueness of a convergent Fourier expansion after the known analytic terms are subtracted.

The zero-fiber-degree electric classes are not covered by (5). Their Fourier weights do not cancel the nonalgebraic zero-degree sectors or the common horizontal series. Nor does (5) address surfaces outside the stated elliptic family. The full research target remains unchanged.
