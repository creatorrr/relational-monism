module

public import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

public section

noncomputable section

namespace RelationalProofs.Jig

structure Point where
  x : ℝ
  y : ℝ
  z : ℝ

def squaredDistance (p q : Point) : ℝ :=
  (p.x - q.x) ^ 2 + (p.y - q.y) ^ 2 + (p.z - q.z) ^ 2

/-- Once ABC is aligned in the xy-plane, the three remaining distances and the
    side of the plane determine the fourth point. -/
theorem fourthPointUnique (p q : Point) (baseX cornerX cornerY : ℝ)
    (baseNe : baseX ≠ 0) (cornerNe : cornerY ≠ 0)
    (sameSide : 0 < p.z * q.z)
    (fromA : squaredDistance p ⟨0, 0, 0⟩ = squaredDistance q ⟨0, 0, 0⟩)
    (fromB : squaredDistance p ⟨baseX, 0, 0⟩ = squaredDistance q ⟨baseX, 0, 0⟩)
    (fromC : squaredDistance p ⟨cornerX, cornerY, 0⟩ =
      squaredDistance q ⟨cornerX, cornerY, 0⟩) :
    p = q := by
  simp only [squaredDistance, sub_zero] at fromA fromB fromC
  have xProduct : baseX * (p.x - q.x) = 0 := by nlinarith [fromA, fromB]
  have sameX : p.x = q.x :=
    sub_eq_zero.mp ((mul_eq_zero.mp xProduct).resolve_left baseNe)
  rw [sameX] at fromA fromC
  have yProduct : cornerY * (p.y - q.y) = 0 := by nlinarith [fromA, fromC]
  have sameY : p.y = q.y :=
    sub_eq_zero.mp ((mul_eq_zero.mp yProduct).resolve_left cornerNe)
  rw [sameY] at fromA
  have zProduct : (p.z - q.z) * (p.z + q.z) = 0 := by nlinarith [fromA]
  have nonzeroSum : p.z + q.z ≠ 0 := by
    intro sumZero
    have opposite : q.z = -p.z := by linarith
    rw [opposite] at sameSide
    nlinarith [sq_nonneg p.z]
  have sameZ : p.z = q.z :=
    sub_eq_zero.mp ((mul_eq_zero.mp zProduct).resolve_right nonzeroSum)
  cases p
  cases q
  simp_all

end RelationalProofs.Jig

end

/-- info: 'RelationalProofs.Jig.fourthPointUnique' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms RelationalProofs.Jig.fourthPointUnique
