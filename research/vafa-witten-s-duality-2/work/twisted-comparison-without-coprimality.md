# Twisted comparison without coprimality

Date: 2026-11-15. Status: new full-series comparison deduced from the general and twisted blowup constructions, awaiting independent review. A Hodge-theoretic accessibility hypothesis remains; the blowup does not remove it.

## Statement

Let $f:\mathcal X\to B$ be a smooth projective family of surfaces with $H_1(X_b,\mathbb Z)=0$ and $p_g(X_b)>0$. Fix a relatively ample class $H$, a prime $r$, and a locally constant flux $w\in R^2f_*\mu_r$. Suppose $w_0$ has nonzero Brauer obstruction on $X_0$.

Assume that in every sufficiently small simply connected analytic neighborhood of $0$ there is a point $b$ where $w_b$ has an integral $(1,1)$ lift. A sufficient condition is the supplied PGL–SL paper's Noether–Lefschetz hypothesis: for some $\beta\in H^{1,1}(X_0)$, the map

$$
T_{B,0}\xrightarrow{\mathrm{KS}}H^1(T_{X_0})
\xrightarrow{\beta\cup\,\mathrm{and\ contraction}}H^2(\mathcal O_{X_0})
\tag{1}
$$

is surjective. The hypothesis concerns one class $\beta$, which need not lift $w_0$.

The separate [congruence Noether–Lefschetz theorem](congruence-noether-lefschetz.md) supplies another sufficient hypothesis: full simple orthogonal monodromy and period-image dimension at least $p_g$, in its stated variable-Hodge setting. It proves the required density for each prescribed residue without a pointwise surjectivity assumption such as (1).

Then a nearby point $b$ and an algebraic integral lift $c_b$ of $w_b$ satisfy the equality of complete normalized formal series

$$
\boxed{z_{X_0,w_0}=I_{X_b,c_b}=r\,\mathsf{VW}^{SU(r)}_{X_b,c_b}.}
\tag{2}
$$

Here $z$ is the nonalgebraic twisted sector in the task, and $I$ is the generalized horizontal contribution. There is **no condition on $w_0H$ modulo $r$**. One comparison point works for the entire series for this flux. Different fluxes can require different points; no simultaneous algebraization of the whole flux group is asserted.

The geometric inputs beyond the supplied paper are the [generalized total blowup theorem](general-blowup.md) and its [Brauer-twisted extension](twisted-blowup-wall.md), with [the fixed-locus identification](blowup-s-duality.md). Their proofs are new deductions in this unit and remain awaiting independent review. Equation (2) is not an evaluation of its ordinary right side.

## Exact supplied hypothesis

The [author source of van Bree–Gholampour–Jiang–Kool](../input/arxiv-2308.02288v2/source/main.tex), Proposition `thm:deform-w-trivial-new`, proves the accessibility hypothesis from (1). Its Theorem `thm:PGL-SLcorr` combines this with deformation invariance and untwisting, but assumes $\gcd(r,wH)=1$ to control stability and identify the entire ordinary moduli problem. The deformation-invariance theorem `thm:definv` has the same coprime setting when algebraic and nonalgebraic fibers are both allowed.

The local Hodge argument is important: a submersion of the real $(1,1)$ bundle gives an open image in the real cohomology. A rational class in that image can be perturbed by $\xi/(rN)$, where $\xi$ lifts $w$, and multiplied by $rN$ to obtain an integral $(1,1)$ class in the prescribed residue. Large representatives are used only after openness has been established. Merely replacing $\xi$ by $\xi+r\gamma$ does not make the period map surjective.

## One relative blowup

After an étale localization of the family, choose a section through a point of $X_0$, and blow it up:

$$
p:\widehat{\mathcal X}\longrightarrow\mathcal X.
$$

Let $E$ be the relative exceptional divisor. Choose $L\gg0$ so that

$$
\widehat H=rL\,p^*H-E
$$

is relatively ample, and take

$$
\widehat w=p^*w+E\pmod r.
$$

The intersection pairing is orthogonal across the exceptional summand, with $E^2=-1$. Consequently

$$
\widehat w\widehat H=rL(wH)+1\equiv1\pmod r.
\tag{3}
$$

This is a uniform coprimality statement for the whole family and every second Chern class. The Brauer obstruction of $\widehat w$ is the pullback of that of $w$.

The Hodge structure decomposes as

$$
H^2(\widehat X_b,\mathbb Z)
=p^*H^2(X_b,\mathbb Z)\oplus\mathbb Z[E],
$$

with $[E]$ flat and of type $(1,1)$. Thus the accessibility hypothesis downstairs gives the same hypothesis upstairs. When using the sufficient criterion (1), its pullback has the same map to $H^2(\mathcal O)$, because $Rp_*\mathcal O_{\widehat X}=\mathcal O_X$. The [period note](blowup-period.md) proves this also at the full deformation-functor level.

Apply the supplied coprime PGL–SL theorem upstairs. There is a nearby point $b$ with algebraic $w_b$, and

$$
z_{\widehat X_0,\widehat w_0}
=I_{\widehat X_b,p^*c_b+E}.
\tag{4}
$$

Any algebraic lift of $\widehat w_b$ can first be adjusted by an $r$-multiple of the exceptional class to have exceptional coefficient one, and then decomposed as $p^*c_b+E$. The downstairs class is integral of type $(1,1)$, so it is a line-bundle class. Normalization and representative invariance are as in [the stability note](stability.md). The factor $q^a$ omitted in the source's later S-duality display is included on both sides of (4), exactly as required by the corrected task.

## Vanishing of the vertical branch at the comparison point

There is a general reason why the second equality in (2) holds. In a smooth projective family with $p_g>0$, every nonzero Seiberg–Witten basic class remains of type $(1,1)$ under parallel transport. Indeed $b_2^+=1+2p_g>1$, so its differential-geometric invariant is deformation invariant, and a nonzero basic class on a Kähler surface is of type $(1,1)$. The latter statement is proved in [Brussee, Corollary 29 and Proposition 35](https://nyjm.albany.edu/j/1996/2-7.pdf). In the algebraic convention $\mathrm{SW}(a)=\widetilde{\mathrm{SW}}(2a-K)$, the same conclusion holds because $K$ is flat in the family and of type $(1,1)$ on every fiber.

The [proved vertical universality formula](../input/arxiv-2602.07898v1/source/VWfromInstantonArXiV.tex), Theorem `thm:Laarakker`, has support only if

$$
c_b\equiv\sum_{i=1}^{r-1}i a_i\pmod{rH^2(X_b,\mathbb Z)},
\qquad \prod_i\mathrm{SW}(a_i)\ne0.
\tag{5}
$$

If (5) held, transporting its right side to $X_0$ would give an integral $(1,1)$ representative of $w_0$. This contradicts its nonzero Brauer obstruction. Hence

$$
V_{X_b,c_b}=0.
\tag{6}
$$

Exactly the same reasoning applies to the blowup family, because $\widehat w_0$ is still nonalgebraic. Therefore $V_{\widehat X_b,p^*c_b+E}=0$ too. This uses the actual support of the vertical theorem and does not presume the unknown closed higher-rank universal functions. At prime rank, the surviving fixed contributions are horizontal and vertical, so

$$
I_{X_b,c_b}=Z_{X_b,r,c_b},\qquad
I_{\widehat X_b,p^*c_b+E}=Z_{\widehat X_b,r,p^*c_b+E},
$$

where $Z=r\mathsf{VW}^{SU(r)}$.

## Cancellation of the multiplier

Put

$$
\mathcal B_{r,1}=\frac{\Theta_{A_{r-1},1}}{\eta^r}.
$$

The twisted and ordinary total blowup identities, together with (4) and (6), give

$$
\mathcal B_{r,1}z_{X_0,w_0}
=z_{\widehat X_0,\widehat w_0}
=I_{\widehat X_b,p^*c_b+E}
=Z_{\widehat X_b,r,p^*c_b+E}
=\mathcal B_{r,1}Z_{X_b,r,c_b}.
$$

The theta coset has $r$ shortest vectors. Thus

$$
\mathcal B_{r,1}
=rq^{(r-1)/(2r)-r/24}(1+O(q)).
$$

It is invertible after its leading monomial is removed. Formal cancellation proves (2). No convergence of an unknown series is required for this step, and no separate generalized horizontal blowup theorem is needed.

## Consequence for a stable formula

Suppose the ordinary horizontal formula is known in slope-coprime determinants on all fibers of the chosen deformation family and their one-point blowups. Equation (3) puts the comparison coefficient into exactly that scope, even when the original flux has zero pairing with every chosen polarization. The complete twisted series is then determined by (4) and division by $\mathcal B_{r,1}$.

For a universal horizontal expression depending only on the intersection lattice, canonical class and Seiberg–Witten data, the comparison formula transfers back to the original flux: all those data are transported by the family. Thus the source's coprimality condition is removed from its application to the full twisted Vafa–Witten series, wherever the Hodge accessibility hypothesis is available.

The same argument permits the initial surface to be any fiber of a connected smooth projective family containing an accessible point. After passing to local trivializations along a path, the upstairs coprime deformation theorem transports the flux to that point. The final algebraization is then performed nearby. This is a connected-family statement, not a claim that every surface deforms to such a family.

In particular, the new congruence theorem applies (with its $H_1(\mathbb Z)=0$ restriction) to sufficiently positive smooth divisors in its Fano and Calabi–Yau threefold setting, and to complete-intersection surfaces of bidegree $(a,b)$ in $\mathbb P^4$ for $2\le a\le5$, $b\ge\max(a,3)$, as well as $(6,6)$ and $(6,7)$. Thus (2) handles every nonalgebraic prime-rank flux in these families, even when its original polarization degree is divisible by $r$. The ordinary horizontal series on the right still has to be evaluated.

## Remaining Hodge obstruction

A blowup cannot make inaccessible period directions accessible. The [blowup-period theorem](blowup-period.md) shows that its maximal Noether–Lefschetz-map rank equals that of the base, and every small deformation of the blowup contracts to a pointed deformation downstairs. A transported flux $p^*w+kE$ is algebraic exactly when $w$ is. This remains true under arbitrarily many point blowups and arbitrarily large integral lifts.

If a family has locally constant Hodge structure, any nonalgebraic residue remains nonalgebraic throughout it. More generally, a fixed transcendental subvariation can obstruct particular residues from acquiring a Hodge lift. Consequently the universal proposition on arbitrary surfaces is not reduced to ordinary sheaf theory by coprimality removal alone. A broader period/monodromy criterion, a genuinely different deformation construction, or a direct twisted enumerative formula is still required.
