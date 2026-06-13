# pseudoscalar_coupling.py — structural derivation of g_agg; the coefficient 'c' is fixed (2026-06-12)
# CLAIM: g_agg = alpha^2 * (1/D) * (1/m_pi) — i.e. 'c' = 1 identically (strict insertion
#        calculus: two photon legs = alpha^2, one dark<->visible bridge crossing = 1/D,
#        scale = the w-quantum k_w = m_pi). The back-computed c ~ 0.958 reported by a
#        referee pass is an artifact: 2-significant-figure rounding x mixed pion convention.
# All numbers 30-digit; zero fits; every register value regenerated from one chain.
from mpmath import mp, mpf, pi

mp.dps = 35

ALPHA  = mpf('0.0072973525693')          # CODATA
D      = 2/(1 + 8*ALPHA)                 # framework master constant
M_PIC  = mpf('0.13957039')               # GeV — PDG charged pion (framework ladder base, k_w theorem)
M_PI0  = mpf('0.1349768')                # GeV — PDG neutral pion (convention check only)
HBARC  = mpf('1.973269804e-16')          # GeV·m
BESIII = mpf('3.55e-4')                  # GeV^-1 — strongest published limit @264 MeV (alp_audit_20260612)

print("="*78)
print("PART 1 — structural insertion enumeration (T2-strict) ⇒ c ≡ 1")
print("  vertex a→γγ legs: photon leg ×2 ⇒ α² ; dark↔visible bridge ×1 ⇒ 1/D ;")
print("  scale = w-quantum k_w = m_π (FQ2 theorem: m_a = D·k_w)")
print("  zero additional insertions permitted ⇒ coefficient c ≡ 1 BY CONSTRUCTION")
g_c6 = ALPHA**2 / (D * M_PIC)
m_a  = D * M_PIC * 1000  # MeV
print(f"  g_aγγ = α²/(D·m_π±) = {mp.nstr(g_c6, 30)} GeV⁻¹")
print(f"        ≈ {mp.nstr(g_c6, 4)} GeV⁻¹   [register said 2.0e-4 — that was 2-sig-fig rounding]")
print(f"  mass cross-check: m_a = D·m_π± = {mp.nstr(m_a, 10)} MeV   [must be 263.74 — register P3]")
assert abs(m_a - mpf('263.74')) < mpf('0.01')

print("="*78)
print("PART 2 — referee an audit pass 'c≈0.958' artifact dissection (back-computed c = g·D·m_π/α²)")
for label, g_in, m_in in [
    ("rounded 2.0e-4 + m_π0 (referee's mix)", mpf('2.0e-4'), M_PI0),
    ("rounded 2.0e-4 + m_π± ",                mpf('2.0e-4'), M_PIC),
    ("unrounded g(C6)  + m_π± (consistent)",  g_c6,          M_PIC),
]:
    c_back = g_in * D * m_in / ALPHA**2
    print(f"  {label:<40} c = {mp.nstr(c_back, 6)}")
print("  ⇒ 0.958 = rounding(2.019→2.0) × pion-convention(135.0/139.6) artifact — NO hidden parameter")
print(f"    check: 0.96678 (mπ0/mπ±) × 0.99055 (2.0/2.019) = {mp.nstr((M_PI0/M_PIC)*(mpf('2.0e-4')/g_c6), 6)}")

print("="*78)
print("PART 3 — try-kill: alternative 'c' / convention candidates vs strongest limit (BESIII 3.55e-4)")
cands = [
    ("c = 2   (extra factor-2 insertion)",        2 * g_c6),
    ("c = 1   (T2-strict, CANONICAL = C6)",       g_c6),
    ("c = 1/D (double bridge)",                   g_c6 / D),
    ("c = 1/2 (half insertion)",                  g_c6 / 2),
    ("C4: one loop factor α→α/π",                 g_c6 / pi),
]
print(f"  {'candidate':<42} {'g (GeV⁻¹)':>14} {'vs BESIII':>12}")
for name, g in cands:
    status = "EXCLUDED" if g > BESIII else "alive (gap)"
    print(f"  {name:<42} {mp.nstr(g, 6):>14} {status:>12}")
print("  ⇒ c=2 EXPERIMENTALLY DEAD; c=1 canonical by T2-strict minimality (zero extra insertions);")
print("    sub-unity variants alive but each requires an unmotivated extra insertion — disclosed band")

print("="*78)
print("PART 4 — derived observables from the single chain (must reproduce register P3)")
m_a_gev = D * M_PIC
gamma = g_c6**2 * m_a_gev**3 / (64 * pi)
ctau  = HBARC / gamma
print(f"  Γ(a→γγ) = g²m³/64π = {mp.nstr(gamma, 10)} GeV   [register: 3.7e-12]")
print(f"  cτ = ħc/Γ = {mp.nstr(ctau*1e6, 6)} μm           [register: 53 μm]")
assert abs(ctau*1e6 - 53) < 1
print("="*78)
print("VERDICT: c ≡ 1 structurally; g_aγγ = α²/(D·m_π±) = 2.019e-4 GeV⁻¹ (one chain, zero knobs);")
print("referee artifact dissolved; c=2 killed by BESIII; loop-convention band C4–C6 disclosed as before.")
