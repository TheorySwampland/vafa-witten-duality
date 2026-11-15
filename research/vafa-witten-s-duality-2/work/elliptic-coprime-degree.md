# Coprime fiber degree and electric difference

Date: 2026-11-15. Status: new deduction from an established Hodge-polynomial theorem, the current polarization result, and the supplied PGL–SL comparison; awaiting independent review. Every nonzero fiber-degree flux is evaluated. All nonzero Fourier projections of the electric family $B+\ell F$ then satisfy the exact S-transformation. Their common average remains a separate problem.

## Source and obstruction theory

Let $X=E(n)$, $n\ge3$, have section $B$, fiber $F$, only irreducible nodal singular fibers, and no multiple fibers, as in [the elliptic projection](elliptic-projection.md). Then $H_1(X,\mathbb Z)=0$, $\chi(\mathcal O_X)=n$, $e(X)=12n$, and $K_X=(n-2)F$.

[Yoshioka, arXiv:math/0106118v1, Theorem 0.2 and Theorem 6.15](https://arxiv.org/pdf/math/0106118v1) proves equality of Hodge polynomials between the complete moduli of stable torsion-free sheaves and $\operatorname{Pic}^0(X)\times X^{[N]}$ whenever $\gcd(r,cF)=1$, using a polarization $B+kF$ with $k\gg0$. Its Hilbert-scheme index satisfies

$$
2N+h^1(\mathcal O_X)=\dim M.
$$

The theorem and its Fourier–Mukai/wall-crossing proof are pinned in [the author source](source/yoshioka-math-0106118v1/main.tex), lines 3338–3370. The comparison covers the compactified moduli, not just an open locus or a birational correspondence. The term “virtual Hodge polynomial” in that source is the usual additive mixed-Hodge invariant; it is not a virtual-cycle Euler integral.

Here that distinction is resolved directly. For a fiber-suitable polarization, every sheaf $E$ in the coprime moduli is stable on the generic elliptic fiber. Any trace-free map

$$
E\longrightarrow E\otimes K_X
$$

restricts to a trace-free endomorphism of a stable bundle on that fiber because $K_X$ is vertical. It is zero there, hence zero globally since the target is torsion-free. Serre duality gives $\operatorname{Ext}^2(E,E)_0=0$. The fixed-determinant moduli is therefore smooth of expected dimension

$$
\operatorname{vd}(c,c_2)=2rc_2-(r-1)c^2-(r^2-1)n.
$$

Since $\operatorname{Pic}^0(X)$ is a point, $2N=\operatorname{vd}$ and the virtual Euler integral equals the ordinary topological Euler characteristic. If

$$
\sum_{N\ge0}h_Nt^N=\prod_{m\ge1}(1-t^m)^{-12n},
$$

then

$$
\boxed{e^{\rm vir}(M(r,c,c_2))=h_{\operatorname{vd}/2}.}
\tag{1}
$$

Negative indices contribute zero. The suitable polarization may depend on the Chern character. This causes no fixed-polarization gap: when $r$ is prime and $cF\neq0\pmod r$, the proved vertical formula is zero, so the [polarization independence of the full VW invariant](stability.md) identifies the horizontal values coefficient by coefficient with any desired polarization, including the generalized definition if needed.

The later [Yoshioka, arXiv:2010.03163v2, Theorem 5.13](https://arxiv.org/html/2010.03163v2#S5.SS3) restates the Hodge comparison more generally. Its displayed formula for the index lacks a factor $1/2$, although the proof explicitly uses $\dim M=2N+q$. The older theorem above avoids this ambiguity. The 2026 paper [arXiv:2604.26204v1, Proposition 0.3](https://arxiv.org/html/2604.26204v1#S0) concerns more general stability parameters but assumes $K_XH\le0$ for its broad Hodge-invariance claim, so that claim is not used on $E(n)$ with $n\ge3$.

## Every nonzero flux degree

Fix a prime $r$ and the polarization

$$
H=rB+\beta F,\qquad \beta>rn,\qquad\gcd(\beta,r)=1.
$$

For every flux with $wF=d\neq0\pmod r$, $wH=\beta d\neq0\pmod r$. The supplied [van Bree–Gholampour–Jiang–Kool source](../input/arxiv-2308.02288v2/source/main.tex), §5.1, therefore applies its original coprime full-series PGL–SL comparison to a nonalgebraic flux. The nearby algebraic lift still has fiber degree coprime to $r$, so (1) evaluates its entire series. No reduction of that degree to one is needed. Algebraic fluxes are evaluated directly by (1), and their vertical contribution is zero.

For an integral lift $\xi$ define

$$
\kappa(w)=-\frac{r-1}{2}\xi^2-\frac{r^2-1}{2}n\pmod r.
$$

This is integral and lift-independent. For $r=2$, the integrality uses $\xi^2\equiv n\pmod2$ when $wF=1$; for odd primes it is immediate. Thus every nonzero fiber-degree sector, twisted or algebraic, is

$$
\boxed{
z_w(q)=q^{-n/(2r)}\sum_{\substack{N\ge0\\N\equiv\kappa(w)\ (r)}}h_Nq^{N/r}
=\frac1r\sum_{j=0}^{r-1}
\exp\!\left(\frac{2\pi i j(n/2-\kappa(w))}{r}\right)
\eta\!\left(\frac{\tau+j}{r}\right)^{-12n}.
}
\tag{2}
$$

For algebraic $c$ of nonzero fiber degree, $U_c=z_c/r$. Formula (2) establishes absolute convergence on all of $\mathbb H$ and holomorphy there for each of these individual flux sectors. It preserves the input's vacuum factor and the analytic phase of the eta function.

## Nonzero electric projection

Put $\zeta=e^{2\pi i/r}$, $s=(-1)^{(r-1)n}$, and $D_j=\eta((\tau+j)/r)^{-12n}$. For $1\le m\le r-1$, let $j$ be the integer in $\{1,\ldots,r-1\}$ with $mj\equiv1\pmod r$. Define

$$
\mathcal U_m=\sum_{\ell=0}^{r-1}\zeta^{-m\ell}U_{B+\ell F},\qquad
\mathcal P_m=\sum_{\ell=0}^{r-1}\zeta^{-m\ell}F^{\rm PSU}_{B+\ell F}.
$$

Let

$$
\gamma_m=
\begin{pmatrix}
r-m&-((r-m)j+1)/r\\
r&-j
\end{pmatrix}\in\mathrm{SL}_2(\mathbb Z),
$$

and write $\varepsilon_m$ for the sign character of $\eta^{12}$ on $\gamma_m$. Explicitly,

$$
\varepsilon_m=
\begin{cases}
(-1)^{m+j},&r\text{ odd},\\
-1,&r=2.
\end{cases}
$$

The complete projected formulas are

$$
\boxed{
\mathcal U_m(\tau)=\frac{s^m}{r}
e^{\pi i n(r-m)/r}D_{r-m},
\qquad
\mathcal P_m(\tau)=s^{m+1}\varepsilon_m^n r^{6n-1}
e^{-\pi i nm/r}D_j.
}
\tag{3}
$$

Both sides are identities of the geometrically defined formal series with these analytic functions. They imply

$$
\boxed{
\mathcal U_m(-1/\tau)
=s\left(\frac{r\tau}{i}\right)^{-6n}\mathcal P_m(\tau),
\qquad m=1,\ldots,r-1.
}
\tag{4}
$$

Thus the earlier degree-one projection is extended to every nonzero character. The formulas concern linear combinations of electric functions; they do not define the individual unevaluated PSU functions by analytic continuation.

## Finite sum derivation

Finite Fourier projection selects the required flux degree:

$$
\mathcal P_m=r\sum_{wF=m}\zeta^{Bw}z_w.
$$

Use the integral decomposition $L=\langle B,F\rangle\perp T$, where $T$ is even unimodular of rank $12n-4$ and signature $-8n$. Write

$$
w=mB+bF+t,\quad b\in\mathbb F_r,\quad t\in T/rT,
$$

and use compatible integral lifts. Then

$$
\xi^2=-nm^2+2mb+t^2,
\qquad
\kappa(w)=K_m-(r-1)mb-\frac{r-1}{2}t^2,
\qquad
K_m=\frac{(r-1)nm^2-(r^2-1)n}{2}.
$$

The weight is $\zeta^{-nm+b}$. Inserting (2), summing over $b$ selects the single index $j=m^{-1}$ and cancels the factor $1/r$. The remaining lattice sum is

$$
\sum_{t\in T/rT}e^{\pi i j(r-1)t^2/r}=r^{6n-2}.
$$

For $j=1$ this is the even-unimodular Gauss sum used in [the earlier projection](elliptic-projection.md). For an odd prime, multiplying the quadratic form by $j$ changes the Gauss sum by the Legendre symbol of $j$ raised to the even rank $12n-4$, hence leaves it unchanged. For $r=2$ there is only $j=1$.

Consequently the directly computed phase of $\mathcal P_m/r^{6n-1}D_j$ is

$$
\exp\!\left(\frac{2\pi i}{r}
\left[-nm+j\left(\frac n2-K_m\right)\right]\right).
$$

Using $mj\equiv1\pmod r$ reduces this phase to $s^{m+1}\varepsilon_m^n e^{-\pi i nm/r}$, giving the second formula in (3). For odd primes the phase can equivalently be written $(-1)^{n(m+j)}e^{-\pi i nm/r}$.

For the SU projection, $\kappa(B+\ell F)=K_0-(r-1)\ell$, where $K_0=-r(r-1)n/2$. A coefficient with index $N$ selects $\ell=N-K_0\pmod r$, and $\zeta^{mK_0}=s^m$. Applying the Euler product gives the first formula in (3).

## Analytic transformation and difference

Set $z=(\tau+j)/r$. The matrix above satisfies

$$
\gamma_m z=\frac{(r-m)\tau-1}{r\tau},\qquad rz-j=\tau.
$$

The eta identity therefore gives

$$
D_{r-m}(-1/\tau)=\varepsilon_m^n\tau^{-6n}D_j(\tau).
$$

The sign character of $\eta^{12}$ sends both $S$ and $T$ to $-1$ and factors through the sign character of $\mathrm{SL}_2(\mathbb F_2)$. For odd $r$, reducing $\gamma_m$ modulo two yields $\varepsilon_m=(-1)^{m+j}$; at rank two it reduces to $T$, giving $-1$. Substituting into (3), using $s^2=1$ and $i^{6n}=(-1)^n$, proves (4) with the exact input sign and weight.

Finite Fourier inversion now evaluates every difference within this electric family:

$$
\boxed{
F^{\rm PSU}_{B+\ell F}-F^{\rm PSU}_{B+\ell'F}
=\frac1r\sum_{m=1}^{r-1}
\bigl(\zeta^{m\ell}-\zeta^{m\ell'}\bigr)\mathcal P_m.
}
\tag{5}
$$

The analogous formula holds for SU. These difference series converge absolutely on $\mathbb H$, are holomorphic there, and satisfy the target S-transformation. This conclusion does not infer convergence of each summand from convergence of its difference.

## Remaining average

For a very general surface with $\operatorname{NS}(X)=\langle B,F\rangle$, the [translation cancellation](elliptic-monodromy.md) removes every nonalgebraic flux of fiber degree zero from the electric average. Its remaining horizontal part is

$$
\mathcal H_B=\sum_{b=0}^{r-1}\zeta^b I_{bF}.
$$

The known vertical formula gives

$$
\mathcal U_0=\sum_{\ell}U_{B+\ell F}=\frac1r\eta(\tau/r)^{-12n},
\qquad
\mathcal P_0=\sum_{\ell}F^{\rm PSU}_{B+\ell F}
=\frac{s}{r}\eta(r\tau)^{-12n}+r\mathcal H_B.
$$

The elementary eta S-transformation shows that the individual electric identities in this family are now equivalent to the remaining formal equality

$$
\boxed{\mathcal H_B=0.}
$$

At rank two on $E(3)$ this is exactly $I_0=I_F$. The all-coprime theorem does not cover these fiber-line determinants, so this last equality is not claimed here. The original universal proposition remains unresolved.

The [horizontal-average continuation](horizontal-average.md) uses rationality and the prime cyclotomic polynomial to show that this one average vanishes exactly when all $I_{bF}$ agree. It also gives an explicit formula for arbitrary nonzero-fiber-degree electric $c$ and extends the same residual criterion to that whole set of electric classes. Zero-fiber-degree electric classes remain separate.
