import Init

/- The order argument at the common top twist in Section 4.2.
   A join models the sum of two subobjects of the section object.
   The function q models the length of the quotient by its argument.
   The existence of these data and the cohomological bounds are inputs. -/

open Lean.Grind Std

namespace GuardComparison

variable {L : Type} [LE L] [IsPreorder L]

/-- If the last path guard lies in the sum of the tree and inactive images,
    the pin together with that sum lies in the closing-edge denominator. -/
theorem denominators
    (join : L → L → L)
    (left : ∀ a b, a ≤ join a b)
    (right : ∀ a b, b ≤ join a b)
    (least : ∀ a b u, a ≤ u → b ≤ u → join a b ≤ u)
    (forest last closing pin : L)
    (path : last ≤ forest)
    (guard : pin ≤ join last closing) :
    join forest pin ≤ join forest closing := by
  have hs : last ≤ join forest closing := le_trans path (left forest closing)
  have hc := least last closing (join forest closing) hs (right forest closing)
  exact least forest pin _ (left forest closing) (le_trans guard hc)

variable {R : Type} [CommRing R] [LE R] [LT R] [IsLinearOrder R] [LawfulOrderLT R] [OrderedRing R]

private theorem loss_bound (a b c : R) (h : a ≤ b) (hc : 0 ≤ c) :
    a - c ≤ b := by grind

/-- The loss is the nonnegative length in degree minus one. -/
theorem length_bound
    (join : L → L → L)
    (left : ∀ a b, a ≤ join a b)
    (right : ∀ a b, b ≤ join a b)
    (least : ∀ a b u, a ≤ u → b ≤ u → join a b ≤ u)
    (forest last closing pin : L)
    (path : last ≤ forest)
    (guard : pin ≤ join last closing)
    (q : L → R) (antitone : ∀ a b, a ≤ b → q b ≤ q a)
    (loss : R) (nonneg : 0 ≤ loss) :
    q (join forest closing) - loss ≤ q (join forest pin) := by
  have h := denominators join left right least forest last closing pin path guard
  have hq := antitone _ _ h
  exact loss_bound _ _ _ hq nonneg

#print axioms denominators
#print axioms length_bound
end GuardComparison
