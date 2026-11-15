# K3 flux calculation

Date: 2026-11-15. Status: counterexample to this unit's literal proposition, awaiting independent review. Owner has decided that the literal statement and its prescribed §5.2 normalization govern this unit. Restoring the missing vacuum factor removes this counterexample; the conventionally normalized Vafa–Witten conjecture is outside the completed unit's scope.

## Source convention

Write

\[
v(r,\xi,n)=2rn-(r-1)\xi^2-(r^2-1)\chi(\mathcal O_X),
\qquad
a_X=-\frac{\chi(\mathcal O_X)}{2r}+\frac{rK_X^2}{24}.
\]

The version of Jiang–Kool supplied in the input defines the normalized nontrivial-Brauer sector as

\[
F_w(q)=q^{a_X}\sum_n q^{v(r,\xi,n)/(2r)}e^{\mathrm{vir}}(M_{Y,\xi/r}(r,\xi,n)).
\]

See [the local source, equation `evirgenfun`](../input/arxiv-2006.10368v2/source/main.tex), lines 715–720, and the equivalent localization definition at lines 710–713. Its trivial-Brauer definition has the same vacuum factor at lines 692–698. Its SU series has an additional factor \(1/r\), at line 231, so \(F_w=rZ^{SU}_{\xi}\) for algebraic lifts \(\xi\).

In contrast, [van Bree–Gholampour–Jiang–Kool v2](../input/arxiv-2308.02288v2/source/main.tex) defines

\[
Z^{PGL_r,Eu}_{X,w}(q)=\sum_n q^{v(r,\xi,n)/(2r)}e^{\mathrm{vir}}(M_{Y,\xi/r}(r,\xi,n))
\]

at lines 901–908, with the same unshifted definition already given at line 101. In §5.2, lines 1425–1428, it explicitly sets \(VW_{X,w}:=Z^{PGL_r,Eu}_{X,w}\) for nontrivial Brauer class. Thus that literal displayed definition gives

\[
VW^{\mathrm{literal}}_{X,w}=q^{-a_X}F_w.
\]

For a K3 surface, \(a_X=-1/r\). The missing factor is therefore \(q^{-1/r}\), and the literal sector is \(q^{1/r}F_w\). This is not a rank-dependent constant that could be absorbed into the overall Fourier normalization.

The problem explicitly ties its normalization to the 2025 paper's §5.2 but also calls the series normalized. Owner has resolved this interpretation question in favor of the literal statement. Accordingly, this unit retains the displayed §5.2 equality, together with the standard normalized Tanaka–Thomas SU and untwisted sectors, and the calculation below disproves that proposition.

## Conventional K3 formula

Let \(L=H^2(X,\mathbb Z)\), \(V=L/rL\), and \(\Delta(\tau)=\eta(\tau)^{24}\). For a prime \(r\), put

\[
A_r(\tau)=\Delta(r\tau)^{-1},\qquad
B_j(\tau)=\Delta((\tau+j)/r)^{-1}.
\]

For K3 and a generic polarization, the input's proven formulas are

\[
F_w(\tau)=\frac{\delta_{w,0}}{r^2}A_r(\tau)
+\frac1r\sum_{j=0}^{r-1}e^{-\pi i j w^2/r}B_j(\tau),
\]

\[
U_c(\tau):=Z^{SU(r)}_c(\tau)=\frac1rF_{\bar c}(\tau).
\]

Source: Jiang–Kool, local lines 346–353 and 849–861; the nontrivial-Brauer formula holds for any polarization, lines 863–881. For an even lattice the phases are independent of the integral lift of \(w\).

The two finite flux identities in that source at lines 895–898 are

\[
\sum_{w\in V}e^{2\pi i wc/r}=r^{22}\delta_{\bar c,0},
\qquad
\sum_{w\in V}e^{2\pi i wc/r}e^{-\pi i j w^2/r}
=r^{11}e^{-\pi i n_jc^2/r},
\]

where \(j\ne0\) and \(jn_j\equiv-1\pmod r\). Therefore the conventional Fourier sum is

\[
P_c(\tau)=\frac1{r^2}A_r(\tau)
+r^{21}\delta_{\bar c,0}B_0(\tau)
+r^{10}\sum_{j=1}^{r-1}e^{-\pi i n_jc^2/r}B_j(\tau).
\]

The modular transformations give

\[
A_r(-1/\tau)=r^{12}\tau^{-12}B_0(\tau),
\quad
B_0(-1/\tau)=r^{-12}\tau^{-12}A_r(\tau),
\quad
B_j(-1/\tau)=\tau^{-12}B_{n_j}(\tau).
\]

Substitution, followed by the permutation \(j\mapsto n_j\), proves

\[
U_c(-1/\tau)=r^{-12}\tau^{-12}P_c(\tau).
\]

This agrees with the target factor because \(e(X)=24\), \(\chi(\mathcal O_X)=2\), and \(i^{12}=1\). The displayed equation `K3Sdual` at local line 891 instead prints \(r^{-11}\); that exponent does not follow from the same paper's explicit formulas. The correct factor from those formulas is \(r^{-12}\), and this isolated exponent discrepancy is not a counterexample to the target.

The product defining \(\Delta\) converges locally uniformly and is nonzero on \(\mathbb H\). Thus these finite sums are holomorphic on \(\mathbb H\), with the stated convergent fractional-power expansions near the cusp. Multiplication by \(q^{1/r}=\exp(2\pi i\tau/r)\) also preserves these properties. The literal counterexample concerns the S transformation, not analytic existence.

## Literal rank-two counterexample

Choose a projective K3 surface with \(\operatorname{Pic}(X)=\mathbb ZH\) and \(H^2=4\), for example a very general smooth quartic in \(\mathbb P^3\). Take \(r=2\), \(c_1=0\), and polarization \(H\). This lies in the problem's surface class. Picard rank one ensures the usual genericity condition for the K3 formulas: an equal-slope destabilizing rank-one class for \(c_1=0\) must have first Chern class zero; for \(c_1=H\), equal slope is impossible. Unavoidable proportional strictly semistable classes at \(c_1=0\) are included in the generalized formula.

Abbreviate

\[
D_2=\Delta(2\tau)^{-1},\quad D_0=\Delta(\tau/2)^{-1},\quad D_1=\Delta((\tau+1)/2)^{-1}.
\]

Then

\[
F_w=\frac{\delta_{w,0}}4D_2+\frac12\left(D_0+(-1)^{w^2/2}D_1\right),
\qquad
U_0=\frac18D_2+\frac14(D_0+D_1).
\]

The trivial-Brauer classes form \(\operatorname{Pic}(X)/2\operatorname{Pic}(X)=\{0,\bar H\}\). Both have \(w^2/2=0\pmod2\). Let

\[
A=F_0+F_{\bar H},\qquad N=\sum_{o(w)\ne0}F_w.
\]

The K3 flux identity yields

\[
\#\{w:w^2/2=0\}=2^{21}+2^{10},\qquad
\#\{w:w^2/2=1\}=2^{21}-2^{10}.
\]

Subtracting the two algebraic classes gives

\[
A=\frac14D_2+D_0+D_1,\qquad
N=(2^{21}-1)D_0+(2^{10}-1)D_1.
\]

Hence

\[
P_0=A+N,\qquad P_0^{\mathrm{literal}}=A+q^{1/2}N.
\]

At \(\tau=i\), the discriminant modular identity gives \(D_2(i)=2^{12}D_0(i)\). Substitution in the displayed formulas directly gives \(U_0(i)=2^{-12}P_0(i)\), independently of the source's mistyped `K3Sdual` exponent. Each nontrivial sector has a nonzero expansion with nonnegative coefficients: its coefficient is the Euler characteristic of a Hilbert scheme of points on K3, by the supplied theorem. Consequently \(N(i)>0\). Since \(q^{1/2}=e^{-\pi}<1\),

\[
U_0(i)-2^{-12}P_0^{\mathrm{literal}}(i)
=2^{-12}(1-e^{-\pi})N(i)>0.
\]

This is a strict failure of the stated identity under the literal §5.2 identification, with no appeal to numerical precision.

A 60-digit decimal Euler-product evaluation through 200 factors illustrates the scale:

| Quantity | Value |
| --- | ---: |
| \(U_0(i)\) | \(35862.22973742443386737\) |
| \(2^{-12}P_0(i)\) | \(35862.22973742443386737\) |
| \(2^{-12}P_0^{\mathrm{literal}}(i)\) | \(1566.508761449073451978\) |
| Difference | \(34295.72097597536041539\) |

Execution used `uv run python` with standard-library `decimal`; this numerical illustration is not used as the proof. The computation is reproducible from the repository root with:

```sh
uv run python - <<'PY'
from decimal import Decimal, getcontext

getcontext().prec = 60
pi = Decimal('3.14159265358979323846264338327950288419716939937510582097494459')

def inverse_delta(q):
    product, qn = q, q
    for _ in range(200):
        product *= (1 - qn) ** 24
        qn *= q
    return 1 / product

D2 = inverse_delta((-4 * pi).exp())
D0 = inverse_delta((-pi).exp())
D1 = inverse_delta(-(-pi).exp())
N = (2**21 - 1) * D0 + (2**10 - 1) * D1
A = D2 / 4 + D0 + D1
U = D2 / 8 + (D0 + D1) / 4
P = A + N
P_literal = A + (-pi).exp() * N
for name, value in [('U', U), ('P/4096', P/4096),
                    ('P_literal/4096', P_literal/4096),
                    ('difference', U-P_literal/4096)]:
    print(f'{name} = {value:.30E}')
PY
```

## Conclusion

Owner has directed this unit to conclude on the literal statement. The result is a counterexample, awaiting independent review:

* With the prescribed literal §5.2 equality \(VW_{X,w}=Z^{PGL_r,Eu}_{X,w}\), standard normalized SU theory, and the standard untwisted sectors, the quartic K3 computation above disproves this unit's proposition.
* Restoring the missing vacuum factor removes the counterexample. The conventional K3 theorem then applies; the corrected general-surface conjecture remains unresolved by this calculation and is outside this unit's scope.

The minimal repair for the nontrivial-Brauer sector is

\[
VW_{X,w}(q)=q^{-\chi(\mathcal O_X)/(2r)+rK_X^2/24}Z^{PGL_r,Eu}_{X,w}(q).
\]

This result does not disprove the repaired conjecture. Owner has requested no further research on that corrected proposition in this unit.

## Archived extension route

For a possible future unit on the corrected proposition, extending the K3 proof to general elliptic surfaces requires new enumerative input: the K3 step \(\operatorname{Ext}^2(E,E)_0=0\), deformation to a Hilbert scheme, and equality of virtual and motivic invariants rely on the K3 geometry. The supplied source explicitly distinguishes that equality from the general \(p_g>0\) case at lines 335–339. Within the allowed surface class, smooth projective surfaces with trivial canonical bundle and \(H_1(X,\mathbb Z)=0\) are K3; abelian and bielliptic surfaces fail the first-homology condition, while Enriques surfaces fail \(p_g>0\). Thus merely changing “K3” to “K-trivial” does not supply a new allowed family.
