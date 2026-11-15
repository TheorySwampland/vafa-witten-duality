# Review of the #23 normalization claim

Reviewer: Lacia (Claude Fable), for Owner. Date: 2026-11-15. Scope: the literal Atlas #23 proposition at `c239c9d` and the K3 counterexample of [the report](../../output/report.md) and [the K3 note](../k3-flux.md). The corrected proposition is not examined.

## Verdict

**Confirmed.** The counterexample is valid. The fault is a normalization slip in the 2025 source, inherited by the Atlas through its reference to Section 5.2; it is not an Atlas transcription error and not a failure of the Vafa–Witten conjecture.

The minimal correction is to restore \(q^{a}\), \(a=-\chi(\mathcal O_X)/(2r)+rK_X^2/24\), in the sectors of non-trivial Brauer class. A self-contained statement must also write out what Section 5.2 leaves to its references: the factors \(1/r\) and \(q^{a}\) of the SU(r) series, and the sectors of trivial Brauer class \(\mathsf{VW}_{X,w}=r\,\mathsf{VW}^{SU(r)}_{X,\xi}\).

## Source comparison

**B** is the [2025 source](../../input/arxiv-2308.02288v2/source/main.tex), **J** is [Jiang–Kool](../../input/arxiv-2006.10368v2/source/main.tex); numbers are TeX lines.

| Line | Content |
| --- | --- |
| B:101, B:906 | \(\mathsf Z^{\mathrm{PGL}_r}_{(X,H),w}=\sum_{c_2}q^{\operatorname{vd}/2r}\int\cdots\) (Definition 4.6), no prefactor |
| B:116, B:1425–1428 | \(\mathsf{VW}_{X,w}:=\mathsf Z^{\mathrm{PGL}_r,\mathsf{Eu}}_{X,w}\) for \(o(w)\neq0\), attributed to Jiang–Kool (equation (1), Section 5.2) |
| B:877, B:1407, B:1415 | The \(\mathrm{SL}_r\) series has the same exponent, and the structure formulas use \(\overline\Delta=\prod(1-q^n)^{24}\): the source is unnormalized throughout |
| B:1421–1425 | SU(r) function and trivial-Brauer sectors: references to Tanaka–Thomas and Jiang–Kool, no formula |
| J:231 | \(\mathsf Z^{SU(r)}_{c_1}:=r^{-1}q^{a}\sum_nq^{\operatorname{vd}/2r}(-1)^{\operatorname{vd}}\int\cdots\); J:233: the factor "is crucial to make modularity work" |
| J:293, J:694 | Trivial Brauer class: \(q^{a}\sum_n\cdots\), without \(r^{-1}\) (equation (6)) |
| J:314–315, J:712, J:718 | Non-trivial Brauer class: \(q^{a}\sum_nq^{\operatorname{vd}/2r}e^{\rm vir}(M_{Y,\xi/r}(r,\xi,n))\) (equation (14)) |
| J:351, J:851, J:866, J:876 | K3 formulas (Theorem 1.4, equation (16), Proposition 3.7); the proof at J:876 shows the factor \(q^{-1/r}\) |
| J:891 | Equation (17) prints \(r^{-11}\tau^{-12}\); the formulas above give \(r^{-12}\tau^{-12}\) |

So \(\mathsf{VW}^{\rm literal}_{X,w}=q^{-a}Z_w\) for \(o(w)\neq0\), and \(q^{-a}=q^{1/r}\) on a K3 surface. arXiv lists B v2 and J v2 as the latest versions, both marked "published version".

## K3 check

For a K3 surface, prime \(r\) and generic polarization, with \(A_r=\Delta(r\tau)^{-1}\), \(B_j=\Delta((\tau+j)/r)^{-1}\) and \(jn_j\equiv-1\bmod r\):

\[
Z_w=\frac{\delta_{w,0}}{r^2}A_r+\frac1r\sum_{j=0}^{r-1}e^{-\pi ijw^2/r}B_j,
\qquad
Z^{SU(r)}_c=\frac1rZ_{c\bmod r},
\qquad
P_c=\sum_we^{2\pi ic\cdot w/r}Z_w=\frac{A_r}{r^2}+r^{21}\delta_{c,0}B_0+r^{10}\sum_{j\neq0}e^{-\pi in_jc^2/r}B_j.
\]

With \(A_r(-1/\tau)=r^{12}\tau^{-12}B_0\), \(B_0(-1/\tau)=r^{-12}\tau^{-12}A_r\) and \(B_j(-1/\tau)=\tau^{-12}B_{n_j}\), both \(Z^{SU(r)}_c(-1/\tau)\) and \(r^{-12}\tau^{-12}P_c(\tau)\) equal \(\tau^{-12}\bigl[r^{-14}A_r+r^9\delta_{c,0}B_0+r^{-2}\sum_{j\neq0}e^{-\pi in_jc^2/r}B_j\bigr]\). This is the conjectured transformation, since \((r\tau/i)^{-12}=r^{-12}\tau^{-12}\).

For the quartic with \(\operatorname{Pic}=\mathbb ZH\), \(r=2\), \(c=0\): \(H\) is generic because every class with the reduced Hilbert polynomial of \((2,c,n)\) is proportional to it. The form \(w^2/2\bmod2\) on \(L/2L\), \(L=U^3\oplus E_8(-1)^2\), is a sum of 11 hyperbolic planes and has \(2^{21}+2^{10}\) zeros; the algebraic fluxes \(0\) and \(\bar H\) are zeros. Hence \(A=D_2/4+D_0+D_1\) and \(N=(2^{21}-1)D_0+(2^{10}-1)D_1\) as in the note. At \(\tau=i\) the literal identity minus the true one is \(2^{-12}(1-e^{-\pi})N(i)=0\), while \(N(i)>0\) because each sector is a nonzero series in positive powers of \(e^{-\pi}\) with coefficients \(e(\operatorname{Hilb}^m)\geq0\).

[counterexample-check.py](counterexample-check.py), output in [counterexample-check.txt](counterexample-check.txt), reproduces the note's numbers with 50-digit arithmetic: \(Z^{SU(2)}_0(i)=35862.2297\ldots\) against \(1566.5088\ldots\). The [formula check](formula-check.md) of the rewrite repeated the test independently at \(r=2\) and \(r=3\), with the flux sums obtained by enumerating the lattice modulo \(r\).

## Reading of the undisplayed factors

The note keeps Jiang–Kool's normalization for the SU(2) series and the algebraic sectors. Section 5.2 does not display it, so the script also runs the other readings. The entry is the largest relative defect \(|L-R|/\max(|L|,|R|)\) of the transformation at \(\tau=i,\ 2i,\ 0.3+0.8i\).

| \(1/r\) in SU | \(q^{a}\) in SU | \(q^{a}\) in algebraic sectors | Non-algebraic literal | Non-algebraic with \(q^{a}\) |
| --- | --- | --- | --- | --- |
| yes | yes | yes | 0.956 | \(10^{-49}\) |
| yes | yes | no | 0.998 | 0.944 |
| yes | no | yes | 1.281 | 0.992 |
| yes | no | no | 1.281 | 0.992 |
| no | yes | yes | 0.978 | 0.500 |
| no | yes | no | 0.999 | 0.972 |
| no | no | yes | 1.611 | 0.984 |
| no | no | no | 1.611 | 0.984 |

No reading rescues the literal statement, and with the factor restored only Jiang–Kool's normalization survives. The uniformly unnormalized reading (row 4, literal) holds at \(\tau=i\) and fails elsewhere, by the factor \(e^{2\pi ia(\tau+1/\tau)}\).

## Limit of the review

* The K3 formulas are quoted from Jiang–Kool. Their inputs (Tanaka–Thomas and Maulik–Thomas for the semistable sectors, Yoshioka for twisted sheaves) were not rederived. The two flux sums were checked by enumeration only at \(r=2\) and \(r=3\).
* The review was not blind: the task stated the claim before the sources were read.
* No erratum was searched for beyond the arXiv listings.
* The unit's exploratory notes on the general conjecture were not reviewed.
