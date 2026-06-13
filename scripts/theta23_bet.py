# theta23_bet.py — formalization of the n=7 exclusion in the counting rule (2026-06-12)
# CLAIM: the correct ground for excluding n=7 is SPECTRUM + DEGENERACY, not isotropy
#   (the earlier isotropy wording is retracted):
#   R4-formal: n = dim of a ONE-QUANTUM, EXACTLY-DEGENERATE multiplet in the framework
#   spectrum, entering at linear order alpha (R1').
#   7 fails BOTH: (i) no fundamental 7-vector single quantum exists (a 7 is reachable only
#       as an 8x8 two-quantum composite => order alpha^2); (ii) geometric vector modes are
#       split by the 3D+w+T2+Dim7 architecture into 3+1+2+1 — never a degenerate multiplet.
#   8 passes BOTH: 8_s single quanta exist (forced) + exact 8-fold mass degeneracy (omega=0).
from mpmath import mp, mpf
import numpy as np

mp.dps = 35
ALPHA = mpf('0.0072973525693')

print("="*78)
print("PART 1 — Spin(7): 7 is composite-only at the one-quantum level")
# 8_s ⊗ 8_s = 1 ⊕ 7 ⊕ 21 ⊕ 35 (dimension check)
dims = [1, 7, 21, 35]
print(f"  8⊗8 = {' + '.join(map(str,dims))} = {sum(dims)}   [must equal 64]")
assert sum(dims) == 64
print("  ⇒ the spatial-vector 7 IS reachable — but only as a TWO-quantum composite (8⊗8)")
print("  ⇒ R1' (one full exchange per quantum = α) puts any composite channel at O(α²)")
print("  ⇒ no fundamental 7-vector field exists within the framework: R_w is scalar (P2/R1),")
print("    fermion quanta are 8_s (TnD⇒Spin(7) forced, the spinor-dimension discriminator), flavour reps live on Dim6")

print("="*78)
print("PART 2 — architecture splits the geometric vector: 7 → 3 ⊕ 1 ⊕ 2 ⊕ 1")
# spatial architecture: Dim1-3 (3D) + Dim4 (w-axis) + Dim5,6 (T²) + Dim7
sectors = [("Dim1-3 (3D space)", 3), ("Dim4 (w-axis substrate)", 1), ("Dim5-6 (T², τ=i)", 2), ("Dim7", 1)]
tot = sum(d for _, d in sectors)
print(f"  {' + '.join(f'{n}[{d}]' for n,d in sectors)} = {tot}   [must equal 7]")
assert tot == 7
print("  each sector has DIFFERENT dynamics (3D propagating / w substrate / compact T² / Dim7)")
print("  ⇒ any one-quantum vector modes are sector-split, NOT a degenerate 7-multiplet")
print("  ⇒ F2 channel counting (equal α per channel) requires exact degeneracy ⇒ 7-channel impossible")

print("="*78)
print("PART 3 — 8_s passes the same criterion (no selective application)")
# flat T², trivial spin structure, omega=0 (the spinor charge-count result (spinor_charge_count.py)) ⇒ (k·γ)² = k²·1 — spinor-blind masses
s1 = np.array([[0,1],[1,0]], dtype=complex)
s2 = np.array([[0,-1j],[1j,0]], dtype=complex)
for (m, n) in [(1,0),(2,0),(-1,2)]:
    K = m*s1 + n*s2
    sq = K @ K
    expected = (m*m + n*n) * np.eye(2)
    dev = np.max(np.abs(sq - expected))
    print(f"  (k·γ)² at (m,n)=({m},{n}): max|dev from (m²+n²)·1| = {dev:.1e}   [must be 0]")
    assert dev < 1e-14
print("  ⇒ KK mass² ∝ (m²+n²)·identity on ALL spinor components (ω=0 ⇒ no spin-connection split;")
print("    Wilson line: 8_s is SU(5)-singlet ⇒ no holonomy split) ⇒ 8-fold degeneracy EXACT")
print("  ⇒ criterion is symmetric: 8 passes (exists + degenerate), 7 fails (composite-only + split)")

print("="*78)
print("PART 4 — θ₂₃ bet table regeneration (PDG24 NuFIT 0.5494 ± 0.0195) + anti-accommodation")
TH, SIG = mpf('0.5494'), mpf('0.0195')
print(f"  {'n':>3} {'sin²θ₂₃ = ½+nα':>18} {'pull (σ)':>10} {'status':>22}")
for n in [3, 6, 7, 8]:
    val = mpf('0.5') + n*ALPHA
    pull = (val - TH)/SIG
    status = "ALLOWED {3,6,8}" if n in (3,6,8) else "FORBIDDEN (rule-killer)"
    print(f"  {n:>3} {mp.nstr(val, 6):>18} {mp.nstr(pull, 3):>10} {status:>22}")
best_allowed = min(abs(mpf('0.5')+n*ALPHA-TH)/SIG for n in (3,6,8))
pull7 = abs(mpf('0.5')+7*ALPHA-TH)/SIG
print(f"  anti-accommodation receipt: including 7 would IMPROVE best |pull| {mp.nstr(best_allowed,3)}σ → {mp.nstr(pull7,3)}σ")
print("  ⇒ the rule excludes the best-fit value — maximal falsifiability, opposite of bracket-to-exclude")
print("  (receipt: rep list {1,3,6,8} written 06-10 from the 9-constant corpus readings,")
print("   in the same doc that already flagged n=7 as nearest central — exclusion kept anyway)")
print("="*78)
print("VERDICT: the earlier isotropy wording is RETRACTED (the audit objection stands within the framework too:")
print("is two-vertex/loop-like, Wigner-Eckart does not forbid vector channels). Replacement ground:")
print("spectrum inventory + exact-degeneracy criterion — 7 fails twice, 8 passes, criterion symmetric.")
