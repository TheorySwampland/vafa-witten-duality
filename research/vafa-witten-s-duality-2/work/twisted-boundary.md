# Twisted boundary and determinant comparison

Date: 2026-11-15. Status: new all-coefficient geometric comparison and an exact finite localization calculation; awaiting independent review. The general S-duality proposition remains unresolved.

Continuation: [the endomorphism-cover theorem](endomorphism-cover.md) now proves $Z_0=Z_1=0$ at every charge. Combined with the comparisons below, it gives $I_F=0$ and vanishing of every odd-charge $I_0$ coefficient. The finite calculations in this note are retained as exact earlier boundary results; higher twisted coefficients are no longer an open target.

The first twisted shell is identified with an existing horizontal series:

$$
\boxed{Z_0=I_F.}
\tag{1}
$$

Moreover, for every odd second Chern class $N$,

$$
\boxed{[q^{N-3}]I_0=[q^{N-3}]I_F.}
\tag{2}
$$

A direct toric evaluation also proves $[q^{3/2}]Z_1=0$, the virtual-dimension-nine coefficient at the previous positivity boundary. Together with the earlier finite vanishing, the resulting bounds are

$$
Z_0=I_F=O(q^3),\qquad Z_1=O(q^{5/2}).
$$

These are formal support bounds, without a claim of convergence.

## Geometric setting

Use rank two on the sectioned $E(3)$ family in [the zero-fiber note](fiber-zero-twisted.md). Its two comparison surfaces carry algebraic classes

$$
a_0^2=-8,\qquad a_1^2=-6,\qquad a_\epsilon B=a_\epsilon F=0.
$$

The complete twisted shell series are represented, coefficient by coefficient and in fact as full formal series, by the normalized stable ordinary moduli with determinant $a_\epsilon+mF$, $m$ odd. This follows from the proved fiber-shift equality and the coprime monodromy transport already recorded there. The vertical branch vanishes because these fluxes lie outside $\langle F\rangle$.

Choose $H=B+\beta F$ with integer $\beta>3$. Ordinary fiber-line horizontal invariants can also be computed at this polarization: the fiber flux $F$ is slope-coprime, and the current polarization and representative invariance results transfer the normalized answer to the conventions of the original task. Throughout, $K=F$, $\chi(\mathcal O)=3$, and the only SW basic classes are $0,F$, with signs $1,-1$.

## Even quadratic shell at every coefficient

Fix an integer $N$ and choose an odd $m$ sufficiently large, in particular $m>N$ and $m\ge5$. On the $a_0$ comparison surface consider

$$
c'=a_0+mF+2B,\qquad
c''=2B+(m-2)F,
\qquad c_2'=N+m-5.
$$

Both determinant choices satisfy

$$
(c')^2=(c'')^2=4m-20,\qquad c'K=c''K=2,
$$

$$
\operatorname{vd}(c',c_2')=\operatorname{vd}(c'',c_2')=4N-9,
\qquad\chi(E)=m-N>0.
$$

Their degrees against $H$ are $m+2\beta-6$ and $m+2\beta-8$. Both are odd and greater than $2KH=2$. Therefore stability equals semistability, the strict inequalities in Mochizuki's sum hold for both SW classes, and every hypothesis of [Göttsche–Kool's Theorem 2.3 and Corollary 3.4](source/gk-1703.07196v4/README.md) is satisfied.

For each fixed SW class $a=0,F$, the two moduli problems have exactly the same universal numerical input

$$
(a^2,ac,c^2,aK,cK,K^2,\chi(\mathcal O)).
$$

Their second Chern index, explicit Euler-characteristic exponents and SW sign also agree. The proved universal formula therefore identifies their virtual Euler numbers. No closed formula or finite truncation for a universal series is needed.

Tensoring by $\mathcal O(-B)$ takes the two numerical classes to

$$
(a_0+mF,N-2),\qquad ((m-2)F,N),
$$

respectively. At this slope-coprime polarization, tensoring gives the required isomorphisms of stable moduli and their obstruction theories. The common normalized exponent is $N-3$: in the first problem it is $(N-2)-1$, while in the fiber-line problem it is $N-3$.

The first coefficient is $[q^{N-3}]Z_0$. The second is $[q^{N-3}]I_F$, since $m-2$ is odd. The latter identification is unaffected by the comparison surface: the algebraic flux $F$ stays coprime to $H$ in the sectioned family, so the same PGL deformation-invariance theorem transports its horizontal virtual-Euler count. The current full VW polarization invariance, with the explicit vertical branch subtracted, identifies it with the horizontal series used in the task. Since $N$ was arbitrary, this proves (1).

This resolves the earlier positivity obstruction for a comparison of these two series. Twisting changes the universal inputs, but it changes them identically on the two sides being compared.

## All odd zero-flux charges

For odd $N$, choose odd $m$ sufficiently large and replace the preceding determinants by

$$
c'=a_0+mF+4B,\qquad
c''=4B+(m-1)F,
\qquad c_2'=N+2m-14.
$$

Now both have

$$
c^2=8m-56,\quad cK=4,\quad\operatorname{vd}=4N-9,
\quad\chi(E)=2m-10-N>0.
$$

The degree $c'H$ is odd. The degree $c''H$ is even, but $\chi(E)$ is odd. A strictly Gieseker-semistable rank-two sheaf would have a rank-one factor with the same reduced Hilbert polynomial, hence with Euler characteristic $\chi(E)/2$, which is impossible. Thus both problems have stable equal to semistable. Taking $m$ large also ensures $cH>2KH$ on both sides.

Mochizuki's universal inputs coincide for each SW class, so their virtual Euler numbers agree. Tensoring the first moduli problem by $\mathcal O(-2B)$ is safe by slope coprimality and identifies it with $(a_0+mF,N-2)$, hence with the coefficient of $Z_0$ at exponent $N-3$.

On the second side, tensoring would give $((m-1)F,N)$, a zero-flux class. Literal Gieseker stability under that tensor operation is not assumed. Instead use the already established invariance of the normalized full VW series under changing the algebraic lift. The zero-flux vertical series is

$$
V_0=-\frac18\eta(2\tau)^{-36}
=-\frac18q^{-3}\prod_{j\ge1}(1-q^{2j})^{-36}.
$$

Its coefficient at $q^{N-3}$ is zero for odd $N$, both before and after the representative change. Thus the full VW comparison at this coefficient is exactly the horizontal comparison. This proves

$$
[q^{N-3}]I_0=[q^{N-3}]Z_0=[q^{N-3}]I_F
\qquad(N\text{ odd}).
$$

The remaining difference $I_0-I_F$ is supported on even second Chern classes. Their common divisibility is genuine: neither an ample twist nor a change of representative makes those numerical classes primitive.

## First boundary of the other shell

For the first not-evaluated odd-shell coefficient, start with determinant $a_1+5F$ and $c_2=3$. This has virtual dimension $9$ and $\chi(E)=0$. Tensoring by $\mathcal O(B)$ gives

$$
c'=a_1+5F+2B,\qquad (c')^2=2,\quad c'K=2,
\quad c_2'=5,\quad\chi(E')=1.
$$

The degree $c'H=2\beta-1$ is odd and greater than two. Mochizuki's theorem now applies. Its SW terms are no longer identical, so they are evaluated using the proved toric localization formula.

The analogous even-shell boundary uses $a_0+5F,c_2=2$. After the same twist it has $c^2=0,cK=2,c_2'=4,\chi(E')=1$, and virtual dimension $7$. That coefficient is also evaluated below, although (1) already identifies it with a previously vanishing coefficient of $I_F$.

## Exact toric reconstruction

The independent calculation uses Definition 3.2 and §4 of the [pinned Göttsche–Kool source](source/gk-1703.07196v4/README.md). It uses rational arithmetic on finitely many torus-fixed Hilbert-scheme configurations. Its implementation and conventions are [gk-toric.py](gk-toric.py) and [gk-toric.md](gk-toric.md).

Write $Z_S(a,c)$ for the source's auxiliary series at $y=1$, keeping its $s,q$ variables. The six computed series are

$$
\begin{array}{lll}
P=Z_{\mathbb P^2}(0,0),&Q=Z_{\mathbb P^2}(0,H),&R=Z_{\mathbb P^2}(H,H),\\
S=Z_{\mathbb P^2}(H,2H),&T=Z_{\mathbb P^1\times\mathbb P^1}(0,0),&U=Z_{\mathbb P^1\times\mathbb P^1}(0,F_1).
\end{array}
$$

Here $F_1$ is a ruling class. The files `gk-toric-P.json`, `gk-toric-Q.json`, `gk-toric-T.json`, `gk-toric-U.json` contain the exact Laurent-polynomial coefficients through $q^5$; `gk-toric-R.json` and `gk-toric-S.json` go through $q^3$.

For $a=0$, the top Chern class of $\mathcal O^{[n_1]}$ kills every term with $n_1>0$, so four of the six computations use only one Hilbert-scheme factor. The two remaining computations have total length at most three. The non-equivariant limit is obtained by introducing one torus scale $\epsilon$ and extracting its constant term; a finite Taylor expansion through degree $2N-|\lambda|$ suffices for a configuration of total length $N$. No truncation in $s$ is used.

The universal exponent identities give exactly

$$
X_0=A_5^2A_7^3=\frac{T^{28}}{UP^{24}},\qquad
Y_0=A_2^2X_0=\frac{S^2T^{22}U^5}{R^2Q^6P^{18}},
$$

$$
X_2=A_3^2X_0=\frac{Q^2T^{31}}{U^4P^{26}},\qquad
Y_2=A_2^2X_2=\frac{S^2T^{25}U^2}{R^2Q^4P^{20}}.
$$

Put $u=2s/(1+2s)$ and $v=-2s/(1-2s)$. Equation (17), together with the Mochizuki prefactor at $\chi(E')=1$, gives the two required virtual Euler numbers as

$$
\operatorname{CT}_s\left[-\frac{u^2v^4}{2s}[q^4]X_0
+2s u^{-2}[q^2]Y_0\right],
$$

$$
\operatorname{CT}_s\left[-\frac{u^3v^5}{4s^2}[q^5]X_2
+u^{-1}v[q^3]Y_2\right].
$$

The extraction script [twisted-boundary.py](twisted-boundary.py) returns

| Virtual dimension | Signed SW contribution of $0$ | Signed SW contribution of $F$ | Virtual Euler number |
| --- | --- | --- | --- |
| $7$ | $2962$ | $-2962$ | $0$ |
| $9$ | $42174$ | $-42174$ | $0$ |

Reproduce the final extraction with

```
uv run --with sympy python research/vafa-witten-s-duality-2/work/twisted-boundary.py
```

The virtual-dimension-nine result is $[q^{3/2}]Z_1=0$. Combined with the earlier support bound, it proves $Z_1=O(q^{5/2})$. Formula (1) and the proved $I_F$ vanishing for $c_2<6$ give $Z_0=O(q^3)$, including the next even-shell coefficient of virtual dimension $11$.

## Source identification limit

The first attempted extraction inserted the Appendix A table directly as the universal functions of Definition 3.2. This produced a discrepancy already visible in the degree-one integral. For example, direct integration on $S^{[1]}=S$ gives coefficients

$$
[q]\log A_3=-\frac1{8s^3},\qquad
[q]\log A_5=-1-\frac1{2s^2}-\frac1{4s^3},
$$

whereas the printed table labels the corresponding coefficients as $3/(4s^3)$ and $-2+1/s^2$. A proposed integral change of basis matched degree one but failed a degree-two test. Its diagnostics are retained in [appendix-basis-diagnostic.py](appendix-basis-diagnostic.py); their output is not interpreted as a geometric invariant.

The exact toric reconstruction above uses the defining integrand and the universal exponent formula directly. It does not use the disputed table identification or the paper's reported finite verification of a conjectural closed formula. Resolving the general table convention is not needed for (1), (2), or the two finite virtual integrals obtained here.

## Remaining geometric problem

Equation (1) reduces the three-series zero-electric problem further. Together with the required equality $I_0=I_F$, it forces $J=2Z_0$. The full-group trace argument recorded in [the modular remainder note](elliptic-modular-remainder.md) then makes vanishing of the remaining geometric series necessary for the complete rank-two S-duality statement on this surface, even with meromorphic continuation allowed.

The present geometric results do not establish that vanishing. They prove the all-odd-charge horizontal comparison, identify $Z_0$ exactly with $I_F$, and evaluate the first odd-shell coefficient beyond the original positivity range. The divisible even-charge horizontal terms and the higher coefficients of $Z_1$ still need a geometric argument.
