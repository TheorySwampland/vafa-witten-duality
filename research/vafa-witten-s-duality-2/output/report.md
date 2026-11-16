# Progress on the corrected Vafa–Witten proposition

Research date: 2026-11-15. **Status: unresolved; quota pause requested by Owner. All new deductions await independent review.**

The corrected proposition is now proved within this exploration for all projective K3 surfaces at every prime rank, and for every relatively minimal sectioned elliptic surface $E(n)$, $n\ge3$, with arbitrary singular fibers at rank two, together with every iterated point blowup of these surfaces. The [rank-three fiber-line theorem](../work/rank-three-fiber-vanishing.md) now also proves the full proposition on very general sectioned nodal $E(3)$ and every point blowup. These conclusions include every polarization, algebraic electric class and representative, strictly semistable charges, cusp convergence, continuation and the exact S-law. Separately, the missing rank-three vertical universal function is now evaluated: its quadratic identity gives branch-independent meromorphic formulas for the full vertical contribution on every surface in the task. General horizontal invariants and the full twisted comparison remain unresolved, so these results do not decide the universal proposition.

The research uses [the authoritative corrected input](../input/23-vafa-witten-s-duality.md). The old quartic-K3 normalization counterexample does not apply.

## Rank-two elliptic theorem

Let $X=E(n)$, $n\ge3$, have a section $B$, fiber $F$, and only integral nodal singular fibers. Its Picard rank need not be two. The [assembled proof](../work/elliptic-rank-two.md) establishes

$$
\boxed{I_{X,c}=0\quad\text{whenever }cF\equiv0\pmod2,}
$$

where $I_{X,c}$ is the entire normalized generalized horizontal series. Every nonalgebraic even-fiber flux also has zero twisted series. All odd-fiber fluxes were already evaluated by finite eta combinations. Thus every term in the full Fourier sum is now determined.

The final new step is a generalized total blowup identity that includes divisible base determinant. Blow up a point on a smooth fiber away from $B$, and write $E$ for its exceptional class. The actual perverse wall construction gives

$$
\widehat Z_E=\frac{\Theta_{A_1,1}}{\eta^2}Z_0,
\qquad Z_0=I_0+V_0.
$$

Independently, [all-height odd-exceptional vanishing](../work/all-height-exceptional.md) gives $\widehat I_E=0$, and the published vertical blowup theorem gives $\widehat V_E=(\Theta_{A_1,1}/\eta^2)V_0$. Subtraction therefore yields

$$
0=\frac{\Theta_{A_1,1}}{\eta^2}I_0.
$$

The multiplier is $2q^{1/6}(1+O(q))$, so $I_0=0$ coefficientwise. The earlier odd-charge comparison and finite charge-two calculation are subsumed by this all-charge conclusion. In particular, charge four is no longer an unknown numerical coefficient.

The [extra-Picard comparison](../work/extra-picard-horizontal.md) proves vanishing for every nonzero algebraic even-fiber residue, and extends the twisted vanishing and Fourier formulas to special nodal members. It uses a polarization avoiding the finite ordinary-sheaf walls uniformly under tensor shifts, followed by an exact Mochizuki numerical match with a comparison surface. It does not assume an unavailable coprime deformation theorem for divisible zero flux.

For an explicit complete formula, set

$$
s=(-1)^n,\quad \rho=(-i)^n,\quad M=2^{6n-2},\qquad
D_0=\eta(\tau/2)^{-12n},\quad D_1=\eta((\tau+1)/2)^{-12n},\quad D_2=\eta(2\tau)^{-12n}.
$$

Write an algebraic electric residue as $c=aB+bF+u$, with $a,b\in\mathbb F_2$ and $u\in\langle B,F\rangle^\perp/2$, and put $q_T(u)=u^2/2\pmod2$. In the task's SU and PSU normalizations,

$$
\begin{array}{lll}
a=0,\ u=0:&U_c=s(-1)^bD_2/16,&P_c=(-1)^bM^2D_0;\\[4pt]
a=0,\ u\ne0:&U_c=0,&P_c=0;\\[4pt]
a=1:&U_c=(D_0+\rho(-1)^{b+q_T(u)}D_1)/4,
&P_c=sD_2/4+i^n(-1)^{b+q_T(u)}MD_1.
\end{array}
$$

The [eta transformation and Gauss sum](../work/all-height-remainder.md), with the extra-Picard extension, prove the exact required S-law. The displayed finite expressions converge absolutely at the cusp and are holomorphic on the upper half-plane. Polarization and representative independence give the full quantifiers stated above.

## Geometric mechanism

The elliptic vanishing rests on a [new low-genus theorem](../work/low-genus-bisection.md): every irreducible bisection on a very general sectioned $E(n)$ has geometric genus at least $n-2$. This extends Ulmer's explicit differential-form argument; it is not attributed to his published rational-curve theorem. A dominating lower-genus family would annihilate those forms and lie in Ulmer's distribution. Its fixed $(j,k)$ image is forced to be a rational graph, whose equation then has odd branching at all $6n$ zeros of the Weierstrass coefficient, a contradiction.

A nonzero canonical-valued trace-free endomorphism of a rank-two sheaf with nontrivial Brauer obstruction would split that obstruction over a quadratic cover of genus at most $n-3$. The genus theorem excludes it. The entire proper twisted moduli space is therefore smooth, including its torsion-free boundary. In even fiber degree its generic endomorphism field gives an integral double cover with positive-genus normalization. On finitely many algebraic strata, a finite étale marking cover carries the generalized Jacobian action. Stabilizers lie in the affine kernel of the map to the normalization's Jacobian. Every orbit has Euler characteristic zero, so constructible integration proves vanishing on the complete proper moduli. See [the endomorphism-cover proof](../work/endomorphism-cover.md) and [the family construction](../work/spectral-family.md).

The [explicit section family](../work/section-comparison-family.md) supplies the required ordinary comparison determinants at every height. Its Weierstrass equation is

$$
y^2=x^3+(2+t^{2j}R(t))x+t^{2j}-R(t),\qquad
P=(t^{-2j},t^{-3j}+t^j).
$$

Generic nodality and nondivisibility of the associated class are proved directly. Exact matching of the seven Mochizuki inputs transports the twisted zero to ordinary horizontal sectors and to the odd exceptional determinant.

The generalized blowup identity uses an actual equivariant threefold perverse heart, rather than a surface heart assumed invariant under tensoring by the canonical bundle. [Trace reduction](../work/trace-framed-flop.md) kills terms with two positive-rank factors and retains the positive reduced/exceptional ordinary deformation complex at a mixed split. [Projective completion](../work/finite-algebra-git.md), [the pushout pair](../work/pushout-wall.md), [the coarse frame line](../work/coarse-frame-line.md) and [the full flag/master construction](../work/full-flag-master.md) provide the proper fixed loci needed by the operational wall-crossing theorem. The mixed operator is established before its numerical rigidity is applied; virtual VW integration is not replaced by Behrend-weighted Euler integration.

The [exact wall word](../work/adjacent-wall-word.md) is

$$
\mathcal F_{m+1}(x,q)=(1+xq^m)^r\mathcal F_m(x,q).
$$

Tensoring determines the initial chamber from its base coefficient. The resulting two-sided product gives precisely $\Theta_{A_{r-1},k}/\eta^r$, with the correct vacuum shift. [The endpoint theorem](../work/blowup-higgs-endpoint.md), using actual Higgs boundedness at a big-nef polarization, supplies the rank-two elliptic application above. The general endpoint and twisted-category extension have now also been assembled, as described next.

## General blowup theorem

The [generalized total theorem](../work/general-blowup.md) proves, in every positive rank and for every algebraic determinant,

$$
Z_{Y,r,p^*c+kE}=\frac{\Theta_{A_{r-1},k}}{\eta^r}Z_{X,r,c}.
$$

The surface can be any smooth projective surface with $H_1(X,\mathbb Z)=0$ and $p_g(X)>0$; the charge need not be coprime or stable. [The all-rank endpoint](../work/general-blowup-higgs-endpoint.md) chooses a generator whose normalized first Chern class is half the ample blowup polarization. Its modified Hilbert polynomial is the ordinary one after translating the variable, plus a common rank term. This removes the auxiliary twist even at strictly semistable charges. [The general master construction](../work/general-master-scope.md) handles both generator conventions, source sums and the finite equal-phase decomposition set.

At prime rank, [the twisted extension](../work/twisted-blowup-wall.md) and [flux normalization](../work/twisted-flux-lift.md) prove the same multiplier for every nonalgebraic flux. The perverse algebra is globally tensored with the Azumaya algebra, and the noncommutative corner obtains its projective pair base from the equivalent gerbe category. Morita-compatible trace, determinant and deformation complexes retain the physical rank in the exceptional operator. Prime index forces every scaling-fixed trace-free Higgs field to vanish; its signed localized invariant is exactly the twisted virtual Euler series in the task.

Thus the identity holds for every flux. [Poisson summation and the exact finite Fourier calculation](../work/blowup-s-duality.md) give

$$
B_k(-1/\tau)=(r\tau/i)^{-1/2}
\sum_\ell e^{-2\pi ik\ell/r}B_\ell(\tau),\qquad
B_k=\Theta_{A_{r-1},k}/\eta^r.
$$

The extra weight is precisely the change $e(Y)=e(X)+1$, while the sign involving $\chi(\mathcal O_X)$ stays fixed. Multiplication and division by these nonzero holomorphic factors transfer cusp convergence and meromorphic continuation in both directions. Therefore **all three clauses of the proposition are equivalent on a surface and its point blowup**. This proves the stated K3 and rank-two elliptic extensions at arbitrary centers, and reduces the universal problem to minimal surfaces. It does not evaluate an unknown minimal-surface series.

## Rank-three elliptic theorem

The [cubic twisted vanishing](../work/cubic-milnor.md) is now combined with the proved higher-rank Mochizuki theorem and an explicit nodal comparison surface to establish

$$
I_0=I_F=I_{2F}=0
$$

on very general sectioned nodal $E(3)$. The comparison surface has a section difference $a$ with $a^2=-18$ and nonzero reduction modulo three. After adding the exceptional determinant, matching the actual eleven-function universal inputs transports the twisted zero to each ordinary exceptional fiber-line sector. The generalized blowup multiplier is nonzero, so division proves the displayed vanishing. [The complete proof and nine-class eta table](../work/rank-three-fiber-vanishing.md) then establish every flux, both analytic clauses and the full S-law, including all point blowups. The argument does not assume a closed general horizontal formula.

## Rank-three vertical identity

Let $P(q)=\prod_{m\ge1}(1-q^m)$, and let $J=\overline B_3^{-1}$ be the geometrically defined zero-color-flux ratio from the old unit. The [new identity](../work/rank-three-identity.md) proves

$$
\boxed{J^2-SJ+\frac{qW^3}{4S}=0,\qquad J(0)=1,}
\qquad
S=\frac{\Theta_{A_2,0}}{P(q)^3},\quad W=\frac{3P(q^3)^3}{P(q)^4}.
$$

The proof uses the actual exceptional color contribution $J_{\rm exc}$ of degree $(1,0,-1)$. Its known geometric sum is $J+J_{\rm exc}=S$. The [shifted-framing calculation](../work/exceptional-cycle.md) gives the independent ratio

$$
\frac{J_{\rm exc}}J=\frac{27q}{4}P(q^3)^9e^{F_+(q)}.
$$

Here $F_+$ is the classical coefficient of the complete first shape response. Geometric blowup regularity classifies its polar part and eliminates all higher odd homogeneous terms. This is an all-order argument, not a fit to coefficients.

The [classical period calculation](../work/classical-period.md) then evaluates

$$
F_+(q)=-\log\frac{27y_+(q)}4-9\log P(q^3),
$$

where $y_+(0)=4/27$ is the nonvanishing critical value of

$$
y(z)=-z\frac{\vartheta_{q^3}(qz)^3}{\vartheta_{q^3}(z)^3}.
$$

The heat equation, two-sheet neck identity and ordinary-hook theta-pole residue give the derivative exactly. The original marked contour fixes the branch and integration constant. Thus $J_{\rm exc}/J=q/y_+$, and the Tate cubic's critical-value equation supplies the displayed quadratic. The earlier direct genus-one determinant route remains a diagnostic with an unresolved cycle allocation; this proof bypasses that route.

This determines the full cohomological rank-three vertical theory. Put $u=q^{-1/8}J$, $v=s-u$, $s=\Theta_{A_2,0}/\eta^3$ and $w=\Theta_{A_2,1}/\eta^3$. Then $uv=w^3/(4s)$. Complementary Seiberg–Witten basic-class pairing makes every full vertical sector a symmetric Laurent polynomial in $u,v$, with coefficients Laurent in $w$. It is consequently rational in $s,w,uv$, so it converges at the cusp and continues meromorphically on the upper half-plane. Individual algebraic roots need not be globally single-valued; the complete vertical sector is branch-independent. This consequence does not identify the horizontal or twisted sector with its predicted S-image.

Independently, [the all-size convergence theorem](../work/rank-three-convergence.md) proves exponential coefficient bounds for the entire connected finite part $R_3$, where $\overline B_3=P(q^3)e^{R_3}$. Neguţ's Heisenberg shuffle action and the ordered Cauchy-chain summation include every external size, background and contact. The [general-rank continuation](../work/all-rank-convergence.md) now proves the same cusp convergence for $R_r$, $\overline B_r=P(q^r)e^{R_r}$ and its inverse at every fixed integer rank $r\ge2$. Its constants may depend on rank; no global continuation of the unknown higher-rank factors is inferred.

The [odd-rank period theorem](../work/prime-rank-period.md) also evaluates the full first response through marked critical values $Y_b$ at complementary torsion classes $1\le b\le(r-1)/2$. The [actual staircase-flux computation](../work/staircase-period.md) gives

$$
\frac{J_r^{\mathrm{stair}}}{J_r}
=\frac{q^{r(r^2-1)/24}}{\prod_{b=1}^{(r-1)/2}Y_b}.
$$

The finite edge constant is computed directly from the source character. For $r>3$, other color configurations remain; this one ratio does not determine all higher-rank vertical universal functions.

## Other established result

The [stability note](../work/stability.md) combines Kuhn–Liu–Thimm wall crossing with Jiang–Kool's formulas to prove the full corrected proposition on projective K3 surfaces for every prime rank and polarization. It also proves algebraic representative invariance by tensoring in the slope theory and then comparing slope and Gieseker invariants. A line-bundle twist preserves the virtual dimension, its parity and every normalization factor.

A specific false nonnegative-discriminant bound in the wall-crossing source is repaired by [the sharp Higgs bound](../work/higgs-bound.md):

$$
\frac{c_2(E)}r-\frac{r-1}{2r^2}c_1(E)^2
\ge-\frac{r^2-1}{24}\frac{(K_XH)^2}{H^2}.
$$

This supplies finite polar support and a finite enlarged wall set; it does not supply a coefficient-growth bound. The new [all-rank big-nef boundedness theorem](../work/nef-higgs-boundedness.md) also bounds the complete equal-slope invariant factor classes at a blowup's pullback polarization, with first-wall attainment and persistent-wall handling proved separately.

On the specified elliptic family, [every nonzero fiber-degree flux](../work/elliptic-coprime-degree.md) is evaluated at every prime rank through Yoshioka's comparison and the PGL–SL deformation theorem. All nonzero electric projections and all pairwise differences of electric sectors of nonzero fiber degree satisfy the analytic S-law. At higher prime rank their common average and zero-fiber sectors remain unresolved.

The [refined framing theorem](../work/framing-genus.md) proves generalized horizontal vanishing whenever $d<1-g$, where $g$ is the gcd of sufficiently large framing dimensions. On $E(n)$, determinant zero and second Chern class $N$, this gives

$$
2rN-(r^2-1)n<1-\gcd(r,N)\ \Longrightarrow\ H_{r,0,N}(y)=0.
$$

Together with the completed borderline rank-two calculation, it proves minimal-positive-charge horizontal vanishing at every prime rank for $n\ge3$. The local charge-four formal cones and their Segre formulas remain recorded as geometric results, although their rank-two numerical total is now known to vanish by the blowup argument.

## Remaining target

The universal proposition still requires full horizontal and twisted-sector evaluation on general minimal surfaces and at every prime rank. No counterexample to its corrected normalization has been found.

The next analytic target is the horizontal rank-two model with one adjoint and one fundamental matter insertion. [Compact-geometric regularity](../work/horizontal-regularity.md) now proves the required coefficientwise regularity of $xz\log Z$, making its four-function reduction unconditional. Exceptional line-bundle shifts eliminate higher polar terms. At the required self-dual specialization, the remaining background is an explicit content-deformed NO fermion trace, and two-jets require only first-color partitions of Durfee length at most two. The exact finite Cauchy determinant and nonlinear spectral resolvent are recorded in [the determinant construction](../work/horizontal-fermion-determinant.md) and [the spectral operator](../work/horizontal-spectral-operator.md). [The final coefficient target](../work/horizontal-residue-target.md) reduces the simple-type calculation to six response combinations, with only two genuinely normal-mass inputs, and a two-term residue on a minimal general-type surface. Closed evaluation and that residue identity remain. [The exact matter target](../work/horizontal-matter-target.md) records the normalization and the additional mass insertions; the adjoint-only vertical calculation does not evaluate them.

The [rank-three vertical synthesis](../work/rank-three-vertical.md) supplies an explicit branch-independent all-surface formula, its exact S-image and a horizontal candidate with the required blowup multiplier. Its equality to the geometric horizontal invariant is still a theorem to prove. The generalized blowup identity now transfers such a theorem from slope-coprime determinants on one-point blowups to all generalized algebraic charges; it does not supply the stable coefficient identity itself.

On the geometric side, [the higher-prime cover theorem](../work/higher-prime-cover.md) proves ordinary Euler vanishing on the complete nontrivial Brauer zero-fiber moduli of very general $E(n)$ at every prime rank. A non-Galois splitting-cover argument and full torsion monodromy exclude rational normalization. At rank three on $E(3)$ the trace-free obstruction dimension is at most one, and nonzero obstruction forces a smooth elliptic cubic cover. The [intrinsic corank-one Milnor identity](../work/corank-one-virtual-euler.md) and [formal Picard argument](../work/cubic-milnor.md) now kill that virtual correction, proving virtual Euler vanishing on the entire twisted zero-fiber moduli at rank three on very general $E(3)$. The proof separates open-and-closed smooth excess components from the intrinsic lci part, and uses a proper determinant-parameter pushforward of the Milnor CSM class; it does not assume virtual Euler additivity over arbitrary strata. [The higher-prime continuation](../work/prime-cayley-route.md) isolates a still-unproved intrinsic general Cayley identity. Broader minimal elliptic families and removal of the coprimality condition from applicable PGL–SL deformation comparisons are also active.

There is a concrete analytic limitation: [the horizontal factorial-growth example](../work/horizontal-divergence.md) proves that the local adjoint-plus-fundamental trace has zero ordinary convergence radius at some regular physical-mass-one parameters. Its Borel transform has exactly radius $1/h$. This does not refute convergence of the eventual nonequivariant geometric series; it requires the response argument to remain formal or control the later cancellations.

The [coprimality-free twisted comparison](../work/twisted-comparison-without-coprimality.md) now identifies every Hodge-accessible nonalgebraic prime-rank flux with one nearby ordinary horizontal and total series, without a polarization-pairing condition. A relative blowup makes the comparison uniformly coprime; the vertical support at the comparison point vanishes because every nonzero SW basic class transports back as a Hodge class. The [prescribed-congruence density theorem](../work/congruence-noether-lefschetz.md) establishes accessibility under full simple orthogonal monodromy and period-image dimension at least $p_g$, including specified Fano/Calabi–Yau divisor and complete-intersection families, with new $(6,6)$ and $(6,7)$ cases in $\mathbb P^4$. [Blowups cannot create missing period variation](../work/blowup-period.md), so arbitrary inaccessible families still require another mechanism.

The [sectioned elliptic extension](../work/sectioned-singular-fiber.md) proves the entire algebraic rank-two sector formula even with reducible or additive singular fibers. Its use of disjoint smooth canonical fibers fixes the SW data, and numerical Mochizuki comparison supplies the coefficients. For integral fibers, a connected smooth projective Weierstrass family and the coprimality-free comparison also prove the full PSU theorem, including cuspidal and $j\equiv0$ cases. The later polarized-torsor construction supplies the missing transport for reducible-fiber sectioned targets by allowing the section to disappear; it does not assume a smoothing preserving the original section, fiber and polarization.

For elliptic surfaces with multiple fibers, [the divisor-form SW polynomial](../work/elliptic-log-sw.md) now gives the full vertical sector at every prime rank. [The coprime-fiber comparison](../work/elliptic-multiple-fiber.md) also evaluates rank-two algebraic sectors of odd generic-fiber degree without a section. The full target remains separate: multiple-fiber multiplicities change both the canonical spectral-cover bound and the available coprime Fourier–Mukai reduction.

The [section-free algebraic theorem](../work/genus-one-horizontal.md) extends every rank-two SU formula to relatively minimal projective genus-one fibrations over $\mathbb P^1$ with no multiple fibers, $H_1=0$ and $\chi\ge3$, allowing arbitrary singular fibers. A sectioned model containing a negative $E_8$ lattice matches any required determinant square and fiber degree; an exceptional determinant makes both comparisons coprime. A separate [period isometry](../work/genus-one-period.md) identifies the primitive Jacobian and polarized torsor variations. The actual polarized family is now constructed in [the torsor transport note](../work/elliptic-twisted-transport.md): torsor directions preserve an ample class while the original section is allowed to disappear. The [completed assembly](../work/elliptic-rank-two-extension.md) proves full rank-two S-duality for every initially sectioned surface in this class with arbitrary Kodaira singular fibers, and every point blowup. Arbitrary initially sectionless torsors and multiple fibers remain outside that full theorem.

The [current horizontal response synthesis](../work/horizontal-response.md) records the exact first normal period, marked second derivative, Durfee-two kernel and connected subtraction. The [local Lax/contact identity](../work/horizontal-lax-system.md) is an exact fermionic identity with its auxiliary descendant retained; no new operational descendant formula is assumed. The [principal-part Ward equation](../work/horizontal-matter-ward.md) and [Banach fixed-point construction](../work/horizontal-profile-convergence.md) now give a convergent germ for the actual classical background profile and its first normal response, despite fixed-equivariant divergence. The higher shape/covariance responses and the final paired residue remain; these results do not prove the general horizontal theorem.

The [research-state map](../work/README.md) links the complete derivations and retains failed approaches. No independent review was commissioned, in accordance with the entry. Owner requested a pause at about 1% weekly quota remaining. The current natural batch is recorded in [the handoff](../work/handoff.md); the universal task remains unfinished.
