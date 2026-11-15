# 23 rewrite notes

Date: 2026-11-15. Worktree `/tmp/atlas-23-fix`, branch `fix/23-normalization`, one commit `6399d7e` on top of upstream `c239c9d`. The local clone's `main` and the fork's `main` were not touched.

## Result

* The #23 dossier is rewritten in the #66 layout: question paragraph, "Specified proposition" with the subsections Setting, SU(r) partition function, Flux sector, PSU(r) partition function and Conjecture, then baseline, significance, and well-posedness and open-status check. The invariants and every series are defined in the file; moduli spaces and obstruction theories are quoted from named sources.
* The record `research/records/23-vafa-witten-s-duality-review-2026-11-15.md` keeps the original proposition verbatim (checked programmatically against `c239c9d`), the pinned claim, the review and the conventions fixed in the rewrite.
* `README.md`, `research/problems/README.md` and the main table are synchronized. The main-table scope label gains "; corrected twisted-sector normalization", parallel to #66 and #109.
* `python3 scripts/check_atlas.py` passes (128 main, 4 subproblems, 8 pending). `git diff --check` passes.
* Scope, ID, placement, precision A, ratings and Supported open are unchanged.

## Needs Owner's attention

1. **Quantifier over algebraic representatives.** Jiang–Kool define a sector of trivial Brauer class from an algebraic lift \(\xi\) of the flux, and independence of the lift is their Conjecture 1.1, clear only when \(\gcd(r,\xi\cdot H)=1\). The original Atlas statement was silent. The dossier asserts the conjecture for every choice of lifts. The alternative "for some choice" is weaker. On K3 the two agree.
2. **Convergence clause.** "Converge near the cusp" became "converge absolutely for \(\operatorname{Im}\tau>T\)", with the series defined as formal sums over exponents in \(-re(X)/24+\tfrac1{2r}\mathbb Z\).
3. **Baseline wording.** The K3 baseline now names Jiang–Kool, Theorems 1.4 and 1.5, as the proved case with this normalization, and keeps Jiang–Tseng for all ranks. The sentence on Liu's correction is replaced by what the v3 text shows: the caveat of the theorem concerns \(H^1(\mathcal O_X)\neq0\), which \(H_1(X,\mathbb Z)=0\) excludes. The Liu citation now also points to the Section 4.6 remark for the cohomological form.
4. **Merge order.** The branch inserts at the same anchors of `README.md`, `research/problems/README.md` and the review-coverage section as PR #3 (#109) and PR #4 (status audit). Whichever merges later needs a trivial rebase. The inserted text names no total counts, so PR #4's count changes do not affect it.
5. **Private link.** The record links the research claim in `ACACIA0047/vafa-witten-duality`, a private repository, as the #109 record does for its unit.

## Formula check against the TeX

**J** is Jiang–Kool 2006.10368v2, **B** is van Bree–Gholampour–Jiang–Kool 2308.02288v2, **L** is Liu 2309.03673v3; numbers are TeX lines. Theorem and equation numbers of J were confirmed on ar5iv, those of B on the arXiv HTML.

| Dossier object | Source | Result |
| --- | --- | --- |
| \(\operatorname{vd}(c,n)\) | J:221, equation (3); B:756 | As printed |
| \(a\), and \(a+\operatorname{vd}/2r=n-(r-1)c^2/2r-re(X)/24\) | J:231 | As printed; the second form by Noether's formula |
| Higgs pair, semistability | J:209, J:781–785 | As printed |
| Pair space \(P_\nu\), pair stability | J:777–785 | As printed |
| \(\operatorname{VW}(c,n)\) from the pair integral | J:806–812, Conjecture 3.5; L:246–256 | Sign and factor as printed; every polarization by L case (ii) |
| Stable case equals the direct invariant | J:814–818 | As printed |
| SU(r) series: \(1/r\), \(q^{a}\), \((-1)^{\operatorname{vd}}\) | J:231, J:818 | As printed |
| Algebraic flux: \(r\,\mathsf{VW}^{SU(r)}_{X,\xi_w}\) | J:293 and J:694, equation (6); J:861 | As printed |
| Flux group, representative, Brauer class | B:366–392, B:521–527 | As printed |
| Brauer–Severi variety, \(w(Y)\), existence | B:248, B:351–372, B:402–404 | As printed |
| \(G\), \(Y\)-sheaf | B:267–273, B:413–415; J:461–469 | B's counit form |
| Twisted Chern character | J:471–484, Definition 2.3 and Proposition 2.4 | As printed, with \(R\pi_*\) |
| \(M_n\), automatic stability, projectivity | J:665–671, Theorem 2.10; B:611–613 | As printed |
| Obstruction theory, virtual dimension | J:557–563, Proposition 2.7 | As printed |
| Non-algebraic series with \(q^{a}\) | J:715–720, equation (14) | As printed; B:906 and B:1427 lack the factor |
| Independence of \(Y\), \(\xi\), \(H\) | J:715–721, J:763 | As printed |
| Fourier sum and phase | J:245, equation (4); J:688 | As printed |
| Transformation, sign and weight factor | J:321–326, Conjecture 1.2; B:1431–1436 | As printed |
| Branch of the weight factor | Not stated in the sources | Kept from the original Atlas statement |

## Choice made where the sources are silent or differ

* The \(Y\)-sheaf condition is B's counit form; J uses the local form \(E|_{Y_i}\cong p^*E_i\otimes\mathcal O_{Y_i}(\lambda_i)\). The two agree by Yoshioka, which was not rechecked.
* \(\mu_r\cong\mathbb Z/r\mathbb Z\) by \(e^{2\pi i/r}\mapsto1\), and \(w(Y)\) normalized by \(w(\operatorname{Proj}\operatorname{Sym}E^\vee)=c_1(E)\bmod r\), as in B:371.
* One definition of \(\operatorname{VW}(c,n)\) through pairs for all classes, with the direct invariant as a stated consequence in the stable case.
* The question paragraph, the Precision and Scope paragraphs and the well-posedness section are rewritten. The significance paragraphs are unchanged except for the closing sentence on what the ratings assess.

## Other source observation, not used

* J:891, equation (17), prints \(r^{-11}\) for \(r^{-12}\).
* J:785 prints \(\dim H^0(S,E(\nu H))=\chi(\operatorname{ch}(\nu H))-1\); the Euler characteristic itself is meant in Conjecture 3.5.
* B:886, footnote: \(M_{Y,\xi/r}(r,\xi,c_2)=M_Y(r,0,c_2+\tfrac{1-r}{2r}\xi^2)\), which relates B's two indexings.
