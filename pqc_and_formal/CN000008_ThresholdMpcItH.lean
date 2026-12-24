import Common

/-!
000008 (Threshold MPC-in-the-Head): Round-2 request validation as an
unforgeability counting statement.

A one-time MAC tag of `λ` bits has `2 ^ λ` equally likely values; `q` forgery
attempts cover at most `q` of them, leaving `2 ^ λ - q` unhit when `q < 2 ^ λ`.
-/

namespace CN000008

/-- Round-2 request validation unforgeability counting bound:
for `q < 2 ^ λ`, at least `1` tag value remains unforgeable (`0 < 2 ^ λ - q`). -/
theorem round2_tag_unforgeable_count (q lam : Nat) (hq : q < 2 ^ lam) :
    0 < 2 ^ lam - q := by
  omega

#print axioms round2_tag_unforgeable_count

end CN000008
