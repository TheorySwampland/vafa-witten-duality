# Generalized total blowup in arbitrary rank

Date: 2026-11-15. Status: new all-rank cohomological total blowup theorem, awaiting independent review. The proof assembles the actual common-heart master construction, all-rank Higgs endpoint and mixed operational wall action. It does not assert the full S-duality proposition.

## Identity and normalization

Let $X$ be a smooth complex projective surface with $H_1(X,\mathbb Z)=0$ and $p_g(X)>0$, and let $p:Y\to X$ be the blowup of any point, with exceptional curve $C$. Fix an integer $r\ge1$ and an algebraic determinant class $c$. Use the same generalized fixed-determinant, trace-free cohomological VW theory as in the specified target, now at rank $r$. Define

$$
Z_{X,r,c}(q)
=\sum_N(-1)^{\operatorname{vd}(c,N)}
\operatorname{VW}_{X}(r,c,N)
q^{\,N-(r-1)c^2/(2r)-r e(X)/24}.
\tag{1}
$$

At prime rank this is $r$ times the target's SU series. Then the coefficientwise blowup identity is

$$
\boxed{
Z_{Y,r,p^*c+kC}
=\mathcal B_{r,k}\,Z_{X,r,c},
\qquad
\mathcal B_{r,k}
=\frac{\Theta_{A_{r-1},k}}{\eta^r}.
}
\tag{2}
$$

Here $k$ can be any integer, and

$$
\Theta_{A_{r-1},k}(\tau)
=\sum_{\substack{a_1,\ldots,a_r\in\mathbb Z\\
a_1+\cdots+a_r=k}}
q^{\frac12\sum_{i=1}^r(a_i-k/r)^2}.
\tag{3}
$$

The theta series depends only on $k\bmod r$. The assertion concerns formal series and ordinary total generalized VW invariants, including divisible charges. It neither asserts convergence of an unknown base series nor determines its coefficients. The rank-one convention in (3) is $\Theta_{A_0,k}=1$.

## Finite coefficient category

Use the actual canonical-threefold contraction and its common perverse heart from [the perverse Higgs construction](perverse-higgs-heart.md). Its local contraction is the conifold, its exceptional simple in chamber $m$ is

$$
S_m=\mathcal O_C(-m-1),
\qquad
\operatorname{ch}(S_m)=(0,C,-m-1/2),
$$

and its two-vertex relative generator exists in every positive rank. Rank does not enter this categorical construction. In particular, an intermediate Higgs field is an actual morphism in the threefold heart; it is not pushed to a potentially nonreflexive surface direct image.

The new [all-rank nef Higgs boundedness theorem](nef-higgs-boundedness.md) supplies the input formerly restricted to rank two. For $H=p^*H_0$, every fixed-charge family of $H$-Higgs-slope-semistable torsion-free sheaves is bounded. All equal-slope invariant saturated subobjects and quotients have finitely many complete Chern characters and are bounded. Repeating this statement decreases rank, giving a finite decomposition-closed collection for each coefficient calculation.

The lower discriminant bound is uniform on a positive-square segment ending at $H$. It need not be nonnegative. Write it as $D_s\ge-C_s$ for ranks $s\le r$. For a wall object of fixed rank $r$ and exceptional torsion length $\ell$, the actual common-heart conditions imply

$$
\ell^2+(2k_m+r)\ell\le D_r(E)+C_r,
\qquad k_m=c_1(E)C+rm.
\tag{4}
$$

After exceptional tensor normalization, $k_m\ge0$. Thus (4) bounds the exceptional length and gives a lower bound on the discriminant of every relevant chamber object. The charge-decreasing recursion in [the adjacent wall word](adjacent-wall-word.md), equation (6), terminates against this lower bound. Negative virtual dimension is not used as a vanishing criterion for total Higgs invariants.

At any mixed Higgs/master torus fixed point, the torsion-free quotient has nilpotent Higgs field of order at most $r$; (4) gives a uniform additional order on exceptional torsion. Consequently the finite decomposition-closed collection is contained in modules over one finite coherent algebra on a projective nilpotent thickening. This is the support statement required for fixed-locus properness, not a claim that the entire nonproper Higgs moduli space is proper.

## Rank-independent auxiliary master

The following construction is unchanged in rank $r$.

* Both generated and cogenerated completion functors are projective over the corner family, by [the finite-algebra completion proof](finite-algebra-git.md). The cogenerated construction takes a kernel after every base change through a locally free presentation; it does not assume that a relative Hom sheaf commutes with base change.
* The exact [pushout pair construction](pushout-wall.md) gives the projective single-pair wall, using [coherent-source pair projectivity](pushout-pair-source.md).
* The [coarse frame line](coarse-frame-line.md) isolates a full corner frame by an ample linearization. Its zero-weight Rees filtrations have semistable corner graded factors with the same reduced Hilbert polynomial and full spaces of global sections.
* The [full-flag master proof](full-flag-master.md) then applies with arbitrary positive rank. In its original adjacent common-heart convention the polynomial identity is

    $$
    h_\beta(t)=2p_\beta(t)+d_\beta,
    \qquad d_\beta=-c_1(\beta)C-r_\beta.
    \tag{5}
    $$

    The corrected relative Quot weight is exactly $Rb$ for a framing saturation defect $b$. It is $-R\dim\ker\sigma_1$ on the kernel one-parameter subgroup. These identities contain no rank-two hypothesis. After saturation, the remaining character and flag line are precisely the operational auxiliary stability. The actual one-dimensional master node is a projective-line quotient construction with its required small weight, rather than an arbitrary variation-of-GIT substitute.
* The projective source-sum pair master compares generator framing with the ordinary framing at the endpoints. Common pullback-line twists shift the framing polynomial. The endpoint uses the opposite ordering of the two generator lines, so its coarse corner must be tracked: for sources $Q_0=\mathcal O_Y(mC+LH/2)$ and $Q_1=\mathcal O_Y((m-1)C+LH/2)$, put $p_\beta(t)=\chi(E_\beta(-mC+(t-L/2)H))$. Then $h_\beta=2p_\beta+d_\beta$ with $d_\beta=c_1(\beta)C+r_\beta m$. Reordering to the actual lower-source common-heart corner gives $\widetilde p_\beta=p_\beta+d_\beta$ and $\widetilde d_\beta=-d_\beta$, exactly (5) for the correspondingly tensor-normalized object. The ordinary framing repeats the upper source; in this lower-first convention its source sum is $3\widetilde p_\beta+2\widetilde d_\beta$. The saturation calculation depends only on $h=ap+bd$ with fixed positive multiplicities, so its corrected weight is still exactly $Rb$. No untracked identification of the two corner conventions is used.

The exact opposite-source and repeated-copy calculation, the coefficientwise HN/local-finiteness argument, and the Azumaya-module version are recorded in [the general master scope](general-master-scope.md). All relevant charges have been bounded before the framing exponent is chosen. Thus exactness and generation of the framing functors hold throughout the coarse-semistable completion family, including every equal-phase factor. The resulting projective auxiliary and master constructions contain every required mixed-torus fixed object. Their reduced fixed loci agree with the original ones; properness is unaffected by finite-type nilpotent thickening. This verifies the operational fixed-locus properness condition in every rank.

## Trace restriction and numerical wall action

The determinant and trace comparison in [the trace-compatible wall note](trace-framed-flop.md) is also independent of rank. For a positive-rank perfect object, trace composed with scalar multiplication is multiplication by that rank, so the scalar block splits over $\mathbb C$. A splitting into two positive-rank factors retains a relative scalar block after total determinant and trace are fixed. Since $p_g(X)>0$, its obstruction cosection makes the actual master fixed virtual class zero.

For one positive factor and an exceptional factor $S_m^{\oplus j}$, the latter has surface rank zero and no such trace block. Its determinant is canonically $\mathcal O_Y(jC)$, independent of the determinant of the multiplicity vector space. Thus the fixed reduction is precisely the positive reduced theory times the unreduced exceptional theory; cross-Ext remains moving. The [actual mixed extension operation](exceptional-extension-operator.md) therefore identifies the surviving wall term before numerical rigidity is applied.

Its threefold pairing is

$$
\chi(E,jS_m)=jr,
\qquad \chi(jS_m,E)=-jr.
\tag{6}
$$

The exceptional rigid category has generalized numbers $1/j^2$, obtained inside the operational theory from its proper pair Grassmannians. Operational rigidity and the one-positive-factor Lie word then give the signed adjacent wall operator

$$
\mathcal F_{m+1}(x,q)=(1+xq^m)^r\mathcal F_m(x,q),
\tag{7}
$$

where

$$
\mathcal F_m(x,q)
=\sum_{k,s}(-1)^{\operatorname{vd}}\operatorname{VW}_m(k,s)
x^kq^{-s-k/2}.
$$

The pairing (6), the exceptional numbers and the sign conversion are independent of the surface, base determinant, second Chern class and Higgs differential. Equation (7) is an identity of actual operational wall contributions. It is not inferred from equality of deformation $K$-classes or from a Behrend-Euler integration map.

## Word and endpoint

Tensoring by $\mathcal O_Y(C)$ gives $\mathcal F_1(x,q)=x^r\mathcal F_0(qx,q)$. Chamber-zero purity forces nonpositive exceptional degree. The unique solution for a given constant exceptional coefficient $g_0$ is

$$
\mathcal F_m(x,q)=g_0(q)
\prod_{j=0}^{m-1}(1+xq^j)^r
\prod_{j\ge1}(1+x^{-1}q^j)^r.
\tag{8}
$$

The proof and precise finite charge algorithm are in [the wall-word note](adjacent-wall-word.md). Its quadratic lower degree bound makes (8) locally finite at every coefficient.

At zero exceptional degree, the perverse counit gives $E=Lp^*F=p^*F$ in every rank. The pullback can have exceptional torsion. Projection formula with $Rp_*\mathcal O_Y=Rp_*\mathcal O_Y(C)=\mathcal O_X$ identifies both actual Higgs Hom complexes, their trace/determinant reductions and their obstruction morphisms. The invariant-subobject and pair arguments identify $g_0$ with the generalized ordinary base invariant.

The [general Higgs endpoint theorem](general-blowup-higgs-endpoint.md) supplies the ordinary endpoint with no coprimality hypothesis. Choose an even sufficiently large integer $L$, an ample class $\widehat H=LH-C$, and

$$
G_L=(\mathcal O_Y\oplus\mathcal O_Y(-C))\otimes p^*\mathcal O_X(LH_0/2).
$$

Its normalized first Chern class is $\gamma_L=\widehat H/2$. On the base, the generator polynomial is exactly $2P_F(n-L/2)$, so it gives ordinary base stability. At the ample endpoint, Riemann–Roch gives

$$
\frac{\chi(G_L^\vee E(n\widehat H))}{2}
=\chi\bigl(E((n-\tfrac12)\widehat H)\bigr)-\frac r8.
\tag{9}
$$

After rank normalization, the common last term and translation of the variable preserve the ordinary Gieseker order, including equality. This removes the auxiliary twist without using slope coprimality.

The endpoint theorem proves the actual all-rank invariant-subobject comparison. The finite wall set near $H$ identifies the direction of all equal-$H$-slope inequalities. Bound (4) eliminates exceptional torsion for large $m$. Uniform relative Serre vanishing puts every bounded invariant saturated factor and quotient into the same perverse heart. The perverse image and ordinary saturation only increase the tested polynomial, so no extra perverse destabilizer remains. For the finite set of factor classes, the large-$m$ comparison $b_L-m(aC)$ is exactly the lexicographic comparison $(-aC,b_L)$ for the nearby ample polarization. Persistent equalities reduce to the ordinary Euler-characteristic comparison in (9). This proves equality of stable and semistable endpoint moduli and their equal-polynomial filtrations, in families.

The choices are simultaneous and noncircular: $L$ is first chosen in the uniform small ample chamber; on equal-$H$-slope classes $b_L$ is independent of $L$, and then $m$ is enlarged for regularity and the finite numerical inequalities. At framing twist $n=Lm+L/2$, the two generator sources are exactly

$$
\mathcal O_Y(-m\widehat H),\qquad
\mathcal O_Y(-m\widehat H-C).
$$

The first is the ordinary Joyce–Song source, and the actual source-sum pair master compares it to the generator framing. At large $m$ the universal Higgs object and trace/determinant obstruction theory are literally the same on both endpoint presentations; at zero exceptional degree their actual deformation triangles and obstruction morphisms are identified by derived pullback. Thus the total ordinary endpoint numbers in (1) are the ones occurring in (8).

## Product normalization and scope

(8) now gives the complete exceptional multiplier. Jacobi's product identity yields

$$
[x^k]\left(
\prod_{j\ge0}(1+xq^j)^r
\prod_{j\ge1}(1+x^{-1}q^j)^r\right)
=q^{k^2/(2r)-k/2}
\frac{\Theta_{A_{r-1},k}}{\prod_{j\ge1}(1-q^j)^r}.
\tag{10}
$$

The change from $-s-k/2$ to the discriminant exponent is $q^{k/2-k^2/(2r)}$, canceling the displayed monomial. The vacuum changes by $-r/24$ because $e(Y)=e(X)+1$. The result is exactly (2). The SU factor $1/r$ is the same on both surfaces.

The wall construction is independent of polarization at the ordinary endpoints by the same total operational wall-crossing theorem used in [the stability note](stability.md). The determinant tensor comparison then permits every representative $p^*c+kC$. No refined all-rank formula, prime-rank-only vertical evaluation or unknown horizontal universal function is required in this calculation.

Formula (2) does not determine a minimal-surface partition function. It only transports that function through a blowup. The rank-two elliptic theorem obtains an absolute vanishing from the additional independent odd-exceptional geometric evaluation; that extra input has not been established for arbitrary rank and surface.

## Nonalgebraic flux at prime rank

Now let $r$ be prime and let $w\in H^2(X,\mu_r)$ be nonalgebraic. Its Brauer image has period and index $r$. The additional inputs needed to run the preceding construction in this category are proved in [the twisted wall note](twisted-blowup-wall.md) and [the flux-lift note](twisted-flux-lift.md). They give

$$
\boxed{
\mathsf{VW}_{Y,p^*w+kC}
=\mathcal B_{r,k}\,\mathsf{VW}_{X,w}
\quad(k\in\mathbb Z).
}
\tag{11}
$$

Here the two series are precisely the twisted-sheaf virtual Euler series in the target, with its vacuum factor. The proof has the following global features.

Choose a weight-one reference bundle $T$ on the fixed $\mu_r$-gerbe and its degree-$d$ Azumaya algebra $\mathcal D$. The perverse algebra is globally $\mathcal A\otimes\mathcal D$, and its corner is the generally noncommutative algebra $\mathcal R\otimes\mathcal D$. The exact idempotent argument works for this corner. Its projective coherent-source pair base is supplied by the equivalent weight-one gerbe category on the projective nilpotent support. The generating sheaf $\bigoplus_{i=0}^{r-1}T^{\otimes i}$ contains every stabilizer character, so the projective Deligne–Mumford pair theorem applies, including on the nonreduced support. This supplies the global corner base required by the module pushout and flag construction; local Morita triviality alone would not supply it.

The actual framing polynomial is that of $\mathcal Hom(T,E)$, not a fractional Hilbert polynomial defined by its geometric rank. Thus the two-vertex identities and determinant characters in the master construction are integral. Since $T$ is pulled back from $X$, its local contribution along $C$ multiplies both the rank and the exceptional constant $d_\beta$ in (5) by the same reference degree $d$. The corrected saturation identity is still $Rb$. Dividing the exceptional stability character by this fixed $d$ only rescales its rational parameter; after clearing denominators this is the same ample GIT construction. No reference-degree factor enters numerical VW integration.

The exceptional gerbe is neutralized by a splitting from the formal neighborhood of the blown-up point. Its twisted simple has geometric curve multiplicity one, determinant $\mathcal O_Y(C)$ and the same spherical Ext complex. Its mixed threefold pairing is $r$, as in (6). Intrinsic trace is $d^{-1}$ times ordinary trace on a $\mathcal D$-module, so scalar followed by trace is multiplication by the geometric twisted rank $r$. The universal extension triangles and Atiyah obstruction maps are global and commute with Morita equivalence. Hence the actual mixed reduction is the same reduced-positive/unreduced-exceptional operation used above. At total rank equal to index $r$ there cannot be two positive-rank factors at all.

Twisted torsion-free rank-$r$ sheaves are automatically stable. Their projective fixed-charge moduli give the bounded underlying family, and the twisted discriminant bound controls exceptional torsion. The large-$m$ torsion inequality therefore forces an ordinary torsion-free endpoint, where there are no smaller positive-rank stability tests. Uniform relative Serre vanishing gives the endpoint heart membership and frames. At zero exceptional degree, the perverse counit and both derived Hom identities are the same pullback identities with their pulled-back Azumaya action. All maps and trace identifications descend globally. Thus both endpoint and fixed-locus properness arguments apply in this category, without a global untwisting line bundle.

It remains to identify the total Higgs endpoint with the target's sheaf count. A scaling-fixed trace-free Higgs field is nilpotent. A nonzero nilpotent endomorphism of a torsion-free twisted sheaf would have a generic image of rank strictly between zero and $r$, contradicting the index condition. Therefore the entire scaling-fixed locus is the zero-Higgs sheaf moduli. Its fixed obstruction theory is the target's trace-free surface theory, and its moving complex is the equivariant Serre dual. Localization gives $(-1)^{\operatorname{vd}}e^{\rm vir}$; the sign in (1) cancels it. Consequently the endpoint series is exactly the target's virtual Euler series. Nonfixed Higgs fields are not claimed to vanish.

Finally, determinant $\mathcal O_Y(kC)$ in the fixed pullback Brauer category represents the lift $p^*w+kC$. Changing the reference twisted bundle to normalize this determinant multiplies its normalized Chern character by $e^{-kC/r}$; changing the integral representative from $p^*\xi$ to $p^*\xi+kC$ multiplies by the inverse factor. The physical Chern character, virtual dimension and grading are unchanged. This proves the exact flux and exponent identification in (11).

For algebraic $w$, equation (11) follows from (2) and the unchanged factor $r$ in the definition of an algebraic flux sector. Thus (11) holds for every flux at every prime rank in the specified surface setting. The [analytic blowup transfer](blowup-s-duality.md) can consequently be applied with its all-flux hypothesis fulfilled: all three clauses of the specified S-duality statement hold on $X$ if and only if they hold on its one-point blowup. This transfer does not by itself prove any of those clauses on an unevaluated minimal surface.
