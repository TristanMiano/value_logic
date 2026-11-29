/- Finite empirical self-licensing. Only Lean core and Std are needed. -/
import Std

namespace W4Docket

abbrev Judge := Nat → Bool
abbrev File := Nat → Option Bool

structure Job where
  id : Nat
  mass : Nat

def Compatible (file : File) (truth : Judge) : Prop :=
  ∀ id y, file id = some y → truth id = y

def unitScore (vote truth : Bool) : Int := if vote = truth then 1 else 0

def upperAt (file : File) (candidate rival : Judge) (id : Nat) : Int :=
  match file id with
  | some y => unitScore (rival id) y - unitScore (candidate id) y
  | none => if candidate id = rival id then 0 else 1

def score (truth judge : Judge) : List Job → Int
  | [] => 0
  | j :: js => (j.mass : Int) * unitScore (judge j.id) (truth j.id) + score truth judge js

def upper (file : File) (candidate rival : Judge) : List Job → Int
  | [] => 0
  | j :: js => (j.mass : Int) * upperAt file candidate rival j.id + upper file candidate rival js

def adversary (file : File) (rival : Judge) : Judge := fun id => (file id).getD (rival id)

theorem adversary_compatible (file : File) (rival : Judge) :
    Compatible file (adversary file rival) := by
  intro id y hy
  simp [adversary, hy]

theorem point_bound (file : File) (truth candidate rival : Judge)
    (sound : Compatible file truth) (id : Nat) :
    unitScore (rival id) (truth id) - unitScore (candidate id) (truth id) ≤
      upperAt file candidate rival id := by
  cases h : file id with
  | some y => simp [upperAt, h, sound id y h]
  | none =>
    cases a : candidate id <;> cases b : rival id <;> cases z : truth id <;>
      simp [upperAt, h, a, b, unitScore]

theorem point_sharp (file : File) (candidate rival : Judge) (id : Nat) :
    unitScore (rival id) (adversary file rival id) -
      unitScore (candidate id) (adversary file rival id) = upperAt file candidate rival id := by
  cases h : file id with
  | some y => simp [upperAt, h, adversary]
  | none =>
    cases a : candidate id <;> cases b : rival id <;> simp [upperAt, h, adversary, a, b, unitScore]

theorem file_bound (file : File) (truth candidate rival : Judge)
    (sound : Compatible file truth) (jobs : List Job) :
    score truth rival jobs - score truth candidate jobs ≤ upper file candidate rival jobs := by
  induction jobs with
  | nil => simp [score, upper]
  | cons j js ih =>
    have h := Int.mul_le_mul_of_nonneg_left (point_bound file truth candidate rival sound j.id)
      (Int.natCast_nonneg j.mass)
    rw [Int.mul_sub] at h
    simp only [score, upper]
    omega

theorem file_sharp (file : File) (candidate rival : Judge) (jobs : List Job) :
    score (adversary file rival) rival jobs - score (adversary file rival) candidate jobs =
    upper file candidate rival jobs := by
  induction jobs with
  | nil => simp [score, upper]
  | cons j js ih =>
    have h := congrArg (fun x : Int => (j.mass : Int) * x) (point_sharp file candidate rival j.id)
    change (j.mass : Int) * (_ - _) = _ at h
    rw [Int.mul_sub] at h
    simp only [score, upper]
    omega

structure Proposal where
  file : File
  suggest : Judge → Judge
  fee : Nat

/-- Each proposed replacement may itself depend on the incumbent. -/
def run (jobs : List Job) (inc : Judge) : List Proposal → Judge × Nat
  | [] => (inc, 0)
  | p :: ps =>
    let next := p.suggest inc
    if upper p.file next inc jobs + (p.fee : Int) ≤ 0 then
      let later := run jobs next ps
      (later.1, p.fee + later.2)
    else run jobs inc ps

/-- A later judge may use an entirely different selection of truthful filings. -/
theorem paid_changes (truth : Judge) (jobs : List Job) (inc : Judge) (ps : List Proposal)
    (sound : ∀ p ∈ ps, Compatible p.file truth) :
    ((run jobs inc ps).2 : Int) + score truth inc jobs ≤ score truth (run jobs inc ps).1 jobs := by
  induction ps generalizing inc with
  | nil => simp [run]
  | cons p ps ih =>
    have first := sound p (by simp)
    have rest : ∀ a ∈ ps, Compatible a.file truth := by
      intro a ha
      exact sound a (by simp [ha])
    by_cases pass : upper p.file (p.suggest inc) inc jobs + (p.fee : Int) ≤ 0
    · have step := file_bound p.file truth (p.suggest inc) inc first jobs
      have tail := ih (p.suggest inc) rest
      simp only [run, pass, ↓reduceIte, Int.natCast_add]
      omega
    · simpa only [run, pass, ↓reduceIte] using ih inc rest

end W4Docket

namespace W4ChangingGate

/-- State can include the currently installed gate, the case file and a finite budget. -/
structure Rules (State Cmd Reply : Type) where
  observe : State → Cmd → Reply
  step : State → Cmd → State

def trace {S A O : Type} (law : Rules S A O) (s : S) : List A → List O
  | [] => []
  | act :: rest => law.observe s act :: trace law (law.step s act) rest

def sameTrace {S T A O : Type} (lhs : Rules S A O) (rhs : Rules T A O) (s : S) (t : T) : Prop :=
  ∀ actions, trace lhs s actions = trace rhs t actions

/-- A portable certificate can relate different representations and different gates. -/
theorem soundRelation {S T A O : Type} (lhs : Rules S A O) (rhs : Rules T A O)
    (rel : S → T → Prop)
    (closed : ∀ s t, rel s t → ∀ a,
      lhs.observe s a = rhs.observe t a ∧ rel (lhs.step s a) (rhs.step t a))
    (s : S) (t : T) (related : rel s t) : sameTrace lhs rhs s t := by
  intro actions
  induction actions generalizing s t with
  | nil => rfl
  | cons a rest ih =>
    obtain ⟨hout, hnext⟩ := closed s t related a
    simp only [trace]
    rw [hout, ih _ _ hnext]

/-- Trace equivalence itself supplies the largest such certificate. -/
theorem traceClosed {S T A O : Type} (lhs : Rules S A O) (rhs : Rules T A O)
    (s : S) (t : T) (eqv : sameTrace lhs rhs s t) (a : A) :
    lhs.observe s a = rhs.observe t a ∧ sameTrace lhs rhs (lhs.step s a) (rhs.step t a) := by
  constructor
  · have one := eqv [a]
    simpa [trace] using one
  · intro rest
    have h := eqv (a :: rest)
    exact (List.cons.inj h).2

end W4ChangingGate
