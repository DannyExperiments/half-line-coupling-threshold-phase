import Std.Tactic

/-- If two inward angles are in open strips with left endpoints
    aπ and bπ, a sum equal to kπ must have a+b < k < a+b+2.
    This lemma isolates the integer conclusion after dividing by π. -/
theorem phaseStripIndex (a b k : Int)
    (lower : a + b < k) (upper : k < a + b + 2) :
    k = a + b + 1 := by
  omega

/-- Two candidate angle sums in the same pair of open strips
    have equal indices whenever both sums are integral multiples of π. -/
theorem samePhaseStripIndex (a b k l : Int)
    (lowerK : a + b < k) (upperK : k < a + b + 2)
    (lowerL : a + b < l) (upperL : l < a + b + 2) :
    k = l :=
  (phaseStripIndex a b k lowerK upperK).trans
    (phaseStripIndex a b l lowerL upperL).symm

#print axioms phaseStripIndex
#print axioms samePhaseStripIndex
