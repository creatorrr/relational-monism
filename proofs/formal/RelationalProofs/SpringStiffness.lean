module

public import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

public section

noncomputable section

namespace RelationalProofs.Springs

def seriesStiffness (k₁ k₂ : ℝ) : ℝ := k₁ * k₂ / (k₁ + k₂)

def parallelStiffness (k₁ k₂ : ℝ) : ℝ := k₁ + k₂

/-- Both springs carry the same force. The outer extension is the sum of the two extensions. -/
theorem seriesForce (k₁ k₂ force : ℝ) (h₁ : 0 < k₁) (h₂ : 0 < k₂) :
    seriesStiffness k₁ k₂ * (force / k₁ + force / k₂) = force := by
  have hsum := add_pos h₁ h₂
  unfold seriesStiffness
  field_simp
  ring

/-- Parallel springs share one extension, and their forces add at the fixtures. -/
theorem parallelForce (k₁ k₂ extension : ℝ) :
    k₁ * extension + k₂ * extension = parallelStiffness k₁ k₂ * extension := by
  unfold parallelStiffness
  ring

theorem fourTimesSeries (k₁ k₂ : ℝ) (h₁ : 0 < k₁) (h₂ : 0 < k₂) :
    4 * seriesStiffness k₁ k₂ ≤ parallelStiffness k₁ k₂ := by
  unfold seriesStiffness parallelStiffness
  rw [← mul_div_assoc]
  apply (div_le_iff₀ (add_pos h₁ h₂)).2
  nlinarith [sq_nonneg (k₁ - k₂)]

end RelationalProofs.Springs

end

/-- info: 'RelationalProofs.Springs.seriesForce' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms RelationalProofs.Springs.seriesForce

/-- info: 'RelationalProofs.Springs.parallelForce' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms RelationalProofs.Springs.parallelForce

/-- info: 'RelationalProofs.Springs.fourTimesSeries' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms RelationalProofs.Springs.fourTimesSeries
