You review and, if confirmed, fix the statement of Physics Atlas #23 for Owner. You were started by Lacia, the designer of Atlas Batch 11.0 (hc terminal t3b, "atlas-batch-11 designer"). Owner wants the same process as for #109, but done by you (Fable) rather than Codex astra, whose reviews Owner found too verbose. Do the checking yourself; you may use your own Claude subagents.

## Background

In Atlas Batch 11.0 the research session "Vafa-Witten #23" (Codex gpt-6-astra ultra) found a normalization discrepancy within about 20 minutes:
* The problem prescribes the exact Section 5.2 conventions of the van Bree–Gholampour–Jiang–Kool source (arXiv:2308.02288v2, lines 901–908 and 1425–1428) and at the same time calls the series normalized.
* The cited Jiang–Kool construction (arXiv:2006.10368v2, equation `evirgenfun`) includes a vacuum factor q^{a_X}, with a_X = −χ(O_X)/(2r) + r K_X^2/24, which Section 5.2 omits; on K3 the literal sector is q^{1/r} times the normalized one.
* Under the literal reading, a very general quartic K3 with r=2 and c_1=0 refutes the proposition. With the factor restored, this counterexample disappears and the general proposition stays open.

Owner decided that the literal statement governs that unit, so the session records the counterexample and completes its goal. The corrected proposition will run later in a new unit.

* Unit (read-only for you, except as below): `$HOME/Project/Research/Topic/vafa-witten-duality/research/vafa-witten-s-duality/`. Read `output/report.md` and `work/k3-flux.md`. The statement copy and the sources are in `input/`.
* Atlas statement: `$HOME/Project/Research/TopicRef/theoretical-physics--problem-atlas--chimingchang/research/problems/23-vafa-witten-s-duality.md`. The local clone has `origin` = the private copy CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang and `upstream` = chimingchang/theoretical-physics-research-atlas.

## Precedents

* #66: commit 4d6e859, merged upstream as PR #2 (`gh pr view 2 -R chimingchang/theoretical-physics-research-atlas`).
* #109: commit 8de03b0, open upstream as PR #3. Its review materials are filed in `$HOME/Project/Research/Topic/qed-infrared-scattering/research/qed-modified-scattering-adiabatic-limit/work/statement-review/`; read its README.
* Owner rejected the first #109 version because it patched the old wording. The accepted version rewrote the statement cleanly and self-contained in the #66 layout. It also:
  * added a dated review record that preserves the original proposition verbatim and the refutation;
  * synced `README.md`, `research/problems/README.md` and the significance table;
  * passed `python3 scripts/check_atlas.py` and `git diff --check`.

## Task

1. Check the discrepancy and the K3 counterexample yourself against the source TeX. Decide whether this is a convention fault in the Atlas formulation (or the source), and what the minimal correction is. Do not try to prove the corrected proposition.
2. If confirmed, rewrite #23 self-contained with the correction, following the precedents.
   * Work in a git worktree under /tmp, on a new branch based on upstream/main (for example `fix/23-normalization`).
   * Do not touch the local clone's `main` or the fork's `main`: PR #3 is open from the fork's `main`, so new commits there would join that PR. Lacia's unit builder also reads the local `main`.
   * Commit to the branch only. Do not push and do not open a PR yet.
3. File the review materials in the old unit under `work/statement-review/`, with a short README like the #109 one. The README gives what the materials are, the branch and commit, and what is not independently reviewed.
   * Add only that directory.
   * Wait until the research session's goal is complete before you commit there: check with `uv run script/codex-tui-monitor/monitor.py atlas-batch-11.0 check --brief` in `/Users/Reiko/Project/Research/research-task`, window `vafa-witten-23`.
   * Then commit and push in `vafa-witten-duality`.
4. Show Owner, in your terminal, the diff summary and a PR draft modelled on PR #3, and tell Lacia with `hc send t3b "<text>"` that it waits for review.
   * After Owner approves, push the branch to the fork with the `yuriever` account (check `gh auth status`) and open the PR to upstream from that branch.
   * The PR body states that this is an AI review outcome, not a certification. Do not include the user's email anywhere.
5. Report to Lacia with hc at the end: the verdict, the corrected statement in one or two sentences, the commit, branch and PR links. If the review does not confirm, change nothing in the Atlas and report.
