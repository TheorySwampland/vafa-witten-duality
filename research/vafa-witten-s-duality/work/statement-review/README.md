# Statement review

Material from the review of this unit's [report](../../output/report.md) and from the revision of the Physics Atlas #23 statement that followed, dated 2026-11-15. It was added after the exploration ended; the unit's research files are unchanged.

## Outcome

* A Claude Fable session confirmed the quartic K3 counterexample to the literal statement. It classified the fault as a normalization slip in van Bree–Gholampour–Jiang–Kool, arXiv:2308.02288v2, Section 5.2, inherited by the Atlas: the sectors of non-trivial Brauer class lack the factor \(q^{a}\), \(a=-\chi(\mathcal O_X)/(2r)+rK_X^2/24\), of Jiang–Kool, arXiv:2006.10368v2, equation (14).
* The same session rewrote #23 as a self-contained statement. The SU(r) series carries \(1/r\) and \(q^{a}\), and every flux sector carries \(q^{a}\).
* Owner approved the revision on 2026-11-15. Atlas commit [`6399d7e`](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/commit/6399d7ebff3e4746b6e5f0ecce6f7375f47ba72f) was pushed on branch `fix/23-normalization`, based on upstream `c239c9d`, and submitted as [PR #5](https://github.com/chimingchang/theoretical-physics-research-atlas/pull/5).

## Not independently reviewed

* The session that reviewed the claim also wrote the revision. A subagent of that session compared the rewritten formulas with the TeX sources; no independent session has reviewed the rewrite.
* Two specifications of the rewrite do not come from the research claim:
    * the conjecture is asserted for every choice of algebraic representatives of the algebraic fluxes, where Jiang–Kool leave independence of the choice as their Conjecture 1.1;
    * "converge near the cusp" is stated as absolute convergence for \(\operatorname{Im}\tau>T\).
* The K3 formulas are quoted from Jiang–Kool; their inputs were not rederived.
* The review was not blind: its task stated the claim.

## File

| File | Content |
| --- | --- |
| [task.md](task.md) | Prompt of the session, verbatim |
| [review.md](review.md) | Review report: verdict, source comparison, K3 check, other readings of the normalization |
| [counterexample-check.py](counterexample-check.py), [counterexample-check.txt](counterexample-check.txt) | Numerical check of the counterexample and of the sixteen normalization readings, with its output |
| [rewrite-notes.md](rewrite-notes.md) | Notes of the rewrite, including the points for Owner and the formula check against the TeX |
| [formula-check.md](formula-check.md), [formula-check/](formula-check/) | Subagent report on the rewritten dossier, its task, scripts and output |
| [pr.md](pr.md) | Title and body of the upstream PR as drafted |

Paths under `/tmp` and to local clones in the prompts and notes refer to working copies of 2026-11-15.
