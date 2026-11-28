/-
W4 reflection. Lean 4 core; run with lean Reflection.lean.
The arithmetic representation and diagonal lemma are hypotheses in the first section.
The second section defines and verifies a finite issue rule directly.
-/
import Std

namespace W4

structure Practice (Sentence : Type) where
  imp : Sentence → Sentence → Sentence
  box : Sentence → Sentence
  proves : Sentence → Prop
  mp : ∀ {a b}, proves (imp a b) → proves a → proves b
  chain : ∀ {a b c}, proves (imp a b) → proves (imp b c) → proves (imp a c)
  applyUnder : ∀ {a b c}, proves (imp a (imp b c)) → proves (imp a b) → proves (imp a c)
  necessitate : ∀ {a}, proves a → proves (box a)
  distribute : ∀ a b, proves (imp (box (imp a b)) (imp (box a) (box b)))
  introspect : ∀ a, proves (imp (box a) (box (box a)))
  diagonal : ∀ a, ∃ b, proves (imp b (imp (box b) a)) ∧ proves (imp (imp (box b) a) b)

theorem lob {S : Type} (j : Practice S) (a : S)
    (reflect : j.proves (j.imp (j.box a) a)) : j.proves a := by
  obtain ⟨b, forward, backward⟩ := j.diagonal a
  have lift : j.proves (j.imp (j.box b) (j.box (j.imp (j.box b) a))) :=
    j.mp (j.distribute b (j.imp (j.box b) a)) (j.necessitate forward)
  have once := j.chain lift (j.distribute (j.box b) a)
  have boxed : j.proves (j.imp (j.box b) (j.box a)) :=
    j.applyUnder once (j.introspect b)
  have localReflection := j.chain boxed reflect
  have provedB := j.mp backward localReflection
  exact j.mp localReflection (j.necessitate provedB)

structure File where
  good : Nat
  bad : Nat
  retained : Nat

/-- Finite total unnormalized mass of actually issued histories under one state. -/
def issuedMass (num den : Nat) (weight : File → Nat) : List File → Nat
  | [] => 0
  | f :: fs => (if num * f.bad ≤ den * f.good then f.retained * weight f else 0)
      + issuedMass num den weight fs

/-- The same rule permits arbitrary file-dependent common retention weights. -/
theorem issueRuleBound (num den : Nat) (fs : List File) :
    num * issuedMass num den File.bad fs ≤ den * issuedMass num den File.good fs := by
  induction fs with
  | nil => simp [issuedMass]
  | cons f fs ih =>
    by_cases ok : num * f.bad ≤ den * f.good
    · have scaled := Nat.mul_le_mul_left (f.retained) ok
      have head : num * (f.retained * f.bad) ≤ den * (f.retained * f.good) := by
        simpa only [Nat.mul_left_comm] using scaled
      simpa [issuedMass, ok, Nat.mul_add] using Nat.add_le_add head ih
    · simpa [issuedMass, ok] using ih

end W4
