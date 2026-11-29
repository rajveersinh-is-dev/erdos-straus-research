# Cycle 05 — adversarial review (Claim L)

A fresh subagent was given ONLY the claim, the domain (odd m in [1,9999],
step 2) and the recorded exact-probe output. It was not shown the proof in
`VERIFICATION.md` or the predicate code. It independently rechecked m =
1,3,5,7,9,11 with exact rationals (`fractions.Fraction`) and swept all 5000
odd m, finding 0 shape/equality failures.

## Objections and outcomes

1. **Integrality of x, t, y, z — REBUTTED.** m odd gives m+1 even, so x=(m+1)/2
   is an integer; t=m·x is an integer; y=t+1, z=t(t+1) are then positive
   integers. No divisibility failure for any odd m.
2. **Ordering at m=1 — REBUTTED as stated, with caveat.** m=1 gives
   (x,y,z)=(1,2,2), a non-strict chain. Claim L asserts only x<=y<=z, which
   holds. Caveat accepted: this is not a distinct-denominator family at m=1
   (y=z); y=z occurs exactly when t=1, i.e. only m=1, and x=y never occurs.
   No claim of distinctness is made anywhere in this cycle.
3. **Identity itself — REBUTTED.** Exact telescoping:
   1/(t+1)+1/(t(t+1)) = 1/t and 1/x+1/t = 2/(m+1)+2/(m(m+1)) = 2/m = 4/(2m).
   It is an identity for all m != 0; oddness is needed only for integrality.
4. **Integer-division trap — REBUTTED, caveat noted.** A predicate using
   floor division `4//(2*m)` would falsely fail for m>2. Our predicate compares
   integers `4*x*y*z == n*(x*y+x*z+y*z)` and never divides; the recorded
   5000/5000 pass is consistent with exact arithmetic.
5. **Finite-check gap — REBUTTED.** 5000 values cannot prove a universal
   statement; objection 3 supplies the complete proof, so the gap is closed.
6. **Novelty / already classical — SUSTAINED.** The construction is two
   textbook identities composed: the Rhind-papyrus expansion
   2/p = 1/((p+1)/2) + 1/(p(p+1)/2) for odd p, followed by the standard split
   1/t = 1/(t+1) + 1/(t(t+1)) (Fibonacci, *Liber Abaci*, 1202). Equivalently
   it is the trivial n == 2 (mod 4) case of Erdős–Straus. Novelty: none, in
   agreement with this cycle's own literature reassessment.

## Verdict

Claim L is correct for every odd m >= 1 (complete proof + exact check), but
not novel. Status remains `mathematically verified / novelty unresolved`
with an explicit `novelty: none` note. No promotion beyond that.

## Cycle-04 review

The still-pending cycle-04 adversarial review was resolved by a second blind
subagent in this same cycle. Seven objections: four rebutted (equation form,
small-n exceptions, off-by-one, ordering); one sustained on blind information
but rebutted with the retained code and cross-check (predicate soundness); two
accepted (finite check uninformative for the general conjecture, arbitrary
cutoff). Its outcome is recorded in `cycles/cycle-04/ADVERSARIAL.md`.
