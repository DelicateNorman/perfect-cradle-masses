# Checks and limitations

## Scope

The free-flight hard-particle model has neither a wall nor simultaneous contacts. The physically allowed order of events is part of a certificate. Conservation alone does not force a solution. An interior mass equal to a unit endpoint decomposes a perfect transfer into consecutive pieces by the impulse equality case. The strict upper bound on interior masses removes such compositions.

The literature includes the odd-wedge three-body collision family and relays with multiple unit blocks. The one-third comparison across arbitrary numbers of particles and collisions has not been located in the sources checked. The source review is limited by the available indexes. The comparison result for unequal endpoints extends the familiar one-pass energy estimate to repeated contacts in this model.

## Mathematical checks

- The incoming and outgoing impulse sums only increase. Their timing gives the nonnegative cross term in Section 2. The energy bound in Section 3 telescopes through effective masses even when previous cuts are crossed more than once.
- The reversed launch uses both time reversal and reflection. The two impulses used on one edge in Section 4 are distinct because an interior equality case is excluded.
- The moving-pair calculation commutes only disjoint contacts. The two sweeps as written in an arbitrary order need not be a realizable list. Section 8 gives a realizable interleaving.
- The singular case of equal pair speeds is separated before division in the recurrence. The smallest member is the known three-particle transfer. At larger lengths every middle mass stays strictly below one.
- The exact examples use rounded rational gaps and exact algebraic masses. An independent computation locates the first actual contact at each step using absolute positions and an alternate velocity rule. Perturbing one mass by a tiny rational amount is sufficient to fail the exact final-state check.

## Outstanding issue

A counterexample must have at least nine particles, and some adjacent pair must meet at least three times. The impulse inequalities are only necessary. The sampled prefix search is not an exhaustive search even at a fixed length. No bound on all longer contact lists has been proved.
