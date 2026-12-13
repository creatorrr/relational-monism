module

public import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

public section

noncomputable section

namespace RelationalProofs.Notch

/-- A probability law on the three records: definite zero, definite one, and unknown. -/
structure RecordLaw where
  zero : ℝ
  one : ℝ
  unknown : ℝ
  zero_nonneg : 0 ≤ zero
  one_nonneg : 0 ≤ one
  unknown_nonneg : 0 ≤ unknown
  total : zero + one + unknown = 1

/-- The row for each input to the translator. False is empty and true is occupied. -/
abbrev Translator := Bool → RecordLaw

/-- Reader B's law conditional on history zero. -/
def targetZero : RecordLaw :=
  ⟨3 / 4, 0, 1 / 4, by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- Reader B's law conditional on history one. -/
def targetOne : RecordLaw :=
  ⟨0, 3 / 4, 1 / 4, by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- Under history zero, A sees an empty notch with probability 3/4. -/
def translatedZero (t : Translator) : RecordLaw := by
  let empty := t false
  let occupied := t true
  exact
    { zero := 3 / 4 * empty.zero + 1 / 4 * occupied.zero
      one := 3 / 4 * empty.one + 1 / 4 * occupied.one
      unknown := 3 / 4 * empty.unknown + 1 / 4 * occupied.unknown
      zero_nonneg := add_nonneg (mul_nonneg (by norm_num) empty.zero_nonneg)
        (mul_nonneg (by norm_num) occupied.zero_nonneg)
      one_nonneg := add_nonneg (mul_nonneg (by norm_num) empty.one_nonneg)
        (mul_nonneg (by norm_num) occupied.one_nonneg)
      unknown_nonneg := add_nonneg (mul_nonneg (by norm_num) empty.unknown_nonneg)
        (mul_nonneg (by norm_num) occupied.unknown_nonneg)
      total := by linarith [empty.total, occupied.total] }

/-- Under history one, A always sees an occupied notch. -/
def translatedOne (t : Translator) : RecordLaw := t true

def totalVariation (p q : RecordLaw) : ℝ :=
  (|p.zero - q.zero| + |p.one - q.one| + |p.unknown - q.unknown|) / 2

def worstError (t : Translator) : ℝ :=
  max (totalVariation (translatedZero t) targetZero)
      (totalVariation (translatedOne t) targetOne)

private theorem oneDifferenceBound (p q : RecordLaw) :
    |p.one - q.one| ≤ totalVariation p q := by
  have hz := le_abs_self (p.zero - q.zero)
  have hz' := neg_le_abs (p.zero - q.zero)
  have hu := le_abs_self (p.unknown - q.unknown)
  have hu' := neg_le_abs (p.unknown - q.unknown)
  have hy := le_abs_self (p.one - q.one)
  have hy' := neg_le_abs (p.one - q.one)
  unfold totalVariation
  apply abs_le.mpr
  constructor <;> linarith [p.total, q.total]

/-- Every unrestricted stochastic translator has worst-case error at least 3/20. -/
theorem lowerBound (t : Translator) : (3 / 20 : ℝ) ≤ worstError t := by
  have zeroBound := (oneDifferenceBound (translatedZero t) targetZero).trans
    (le_max_left (totalVariation (translatedZero t) targetZero)
      (totalVariation (translatedOne t) targetOne))
  have oneBound := (oneDifferenceBound (translatedOne t) targetOne).trans
    (le_max_right (totalVariation (translatedZero t) targetZero)
      (totalVariation (translatedOne t) targetOne))
  have falsePositive := le_trans (le_abs_self _) zeroBound
  have missedOne := le_trans (neg_le_abs _) oneBound
  change 3 / 4 * (t false).one + 1 / 4 * (t true).one - 0 ≤ worstError t at falsePositive
  change -((t true).one - 3 / 4) ≤ worstError t at missedOne
  linarith [(t false).one_nonneg]

/-- On empty, announce definite zero. On occupied, draw from the six-and-four bag. -/
def bagTranslator : Translator
  | false => ⟨1, 0, 0, by norm_num, by norm_num, by norm_num, by norm_num⟩
  | true => ⟨0, 3 / 5, 2 / 5, by norm_num, by norm_num, by norm_num, by norm_num⟩

theorem bagAttains : worstError bagTranslator = 3 / 20 := by
  norm_num [worstError, totalVariation, translatedZero, translatedOne, targetZero,
    targetOne, bagTranslator]

/-- The minimum is attained and equals the forward deficiency in this model. -/
theorem optimal : ∃ t : Translator, worstError t = 3 / 20 ∧
    ∀ other : Translator, worstError t ≤ worstError other := by
  refine ⟨bagTranslator, bagAttains, ?_⟩
  intro other
  rw [bagAttains]
  exact lowerBound other

end RelationalProofs.Notch

end

/-- info: 'RelationalProofs.Notch.optimal' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms RelationalProofs.Notch.optimal
