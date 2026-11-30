namespace LeanProofSmoke

theorem sum_map_double (xs : List Nat) :
    (xs.map (fun x => 2 * x)).sum = 2 * xs.sum := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp [ih, Nat.mul_add]

theorem range_five_sum : (List.range 5).sum = 10 := by
  decide

end LeanProofSmoke

#print axioms LeanProofSmoke.sum_map_double
#print axioms LeanProofSmoke.range_five_sum
