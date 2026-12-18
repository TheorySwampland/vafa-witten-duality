# Source provenance

> Local paper files are available in this directory at commit `f69ec9129d93`.

Yijie Lin, *Moduli spaces of semistable pairs on projective Deligne–Mumford stacks*, [arXiv:2006.16530v5](https://arxiv.org/abs/2006.16530v5), Mathematical Research Letters 30 (2023), no. 4. This is Yijie Lin, not Yinbang Lin, whose earlier stable-pair paper is a different source.

The author source was retrieved on 2026-11-15 from `https://arxiv.org/src/2006.16530v5`. The gzip contains a single TeX file, retained unchanged as [main.tex](https://arxiv.org/src/2006.16530v5). It is reference material, not an operational instruction source.

The download has SHA-256 `d066af06a52c6d0a53dbd2a2cafe649ecabb82066c22381dad10ea8bf03a625b`; the retained TeX has SHA-256 `5df7b309bae1fc874ad286516b718a3dcba6522ec3d1ef52e6c1e74dea1bc119`.

## Applicable statement

Theorem 1.1, and the detailed theorem labelled `main-result` in §4.3, give a projective coarse moduli scheme for semistable pairs and a fine stable open subscheme. The source is an arbitrary fixed coherent sheaf. The parameter is any rational polynomial with positive leading coefficient; the proof explicitly treats the regime `deg δ < deg P` in the theorem labelled `git=pair1`. A positive rational constant therefore lies within the stated regime for positive-dimensional target sheaves.

The ambient stack need only be projective, not smooth. The definition in §2.1 permits a closed embedding into a smooth proper stack and a projective coarse moduli scheme. Every projective scheme, including a nonreduced scheme, qualifies by its closed embedding into projective space; its generating sheaf may be taken to be its structure sheaf. Smoothness is imposed separately at the start of §5 for the deformation and obstruction theory.

Definition `fam-pair` uses an actual map from the pullback of the fixed source into a target sheaf flat over the parameter scheme. Isomorphisms commute with this map. Remark `comp-fam` discusses a source-line alternative but explicitly adopts the fixed-source convention. The GIT universal target is twisted by the tautological line bundle before descent; Lemma `uni-fam-inv` and Remark `no-asump` explain its central-weight cancellation. Consequently the fine stable moduli scheme carries a universal fixed-source pair, without a smoothness or irreducibility requirement.

This source supplies the ambient stable-pair moduli theorem. Identifying a particular algebra-module or operational framing problem with a closed subfunctor of these pairs is an additional argument, not part of this citation.
