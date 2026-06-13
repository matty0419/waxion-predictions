#!/usr/bin/env python3
# Look-elsewhere audit. For each matched constant:
# declare the candidate space EXPLICITLY (conservative = over-inclusive), then count
#   E_closer = number of space candidates landing AT LEAST AS CLOSE to experiment as ours
#   E_1sig   = number of space candidates within +-1 sigma_exp (chance hits at experimental precision)
# E >~ 1 => chance-level; E << 1 => surprising even after paying full look-elsewhere inside the space.
# Corpus history (append-only): tries per observable = {weinberg:4, theta12:1, theta13:1, alpha_s:2, tau_e:2}.
from math import gcd

PHI = (1 + 5**0.5) / 2
A0 = 0.0072973525693          # Thomson alpha
AMZ = 1 / 127.951             # alpha(M_Z)

def frac_bases(qmax=20):
    out = set()
    for q in range(2, qmax + 1):
        for p in range(1, q):
            if gcd(p, q) == 1: out.add(p / q)
    return sorted(out)

BASES = frac_bases(20)                          # 124 reduced fractions in (0,1), q<=20
ADD_K = [k for k in range(-8, 9)]               # additive tokens k*alpha, |k|<=8 (over-inclusive)
MUL_K = [k / 4 for k in range(-16, 17)]         # multiplicative tokens k/4 in [-4,4] quarter steps (over-incl.)

def audit(name, ours, obs, sig, cands):
    d_ours = abs(ours - obs)
    closer = sum(1 for c in cands if abs(c - obs) <= d_ours)
    within = sum(1 for c in cands if abs(c - obs) <= sig)
    inwin  = sum(1 for c in cands if abs(c - obs) <= 50 * sig)
    print(f"{name:9s} |space|={len(cands):7d} (within 50sig: {inwin:5d})  |D|={d_ours:.2e}  "
          f"E_closer={closer-1:3d}+ours  E_1sig={within:4d}")
    return closer - 1, within

print("=== declared spaces (conservative / over-inclusive) ===")
print(f"bases: {len(BASES)} reduced p/q, q<=20 | additive k in [-8,8] | multiplicative k/4 in [-4,4]\n")

# theta12 = 3/10 + alpha  (space: base + k*alpha)
cand12 = [b + k * A0 for b in BASES for k in ADD_K]
audit("theta12", 3/10 + A0, 0.307, 0.013, cand12)

# theta_W = (3/13)(1+a(MZ)/4)  (space: base*(1+k*alpha(MZ)/4) quarter-grid)
candW = [b * (1 + k * AMZ) for b in BASES for k in MUL_K]
audit("theta_W", (3/13) * (1 + AMZ / 4), 0.23122, 0.00006, candW)

# theta13 = 3*alpha  (space: k*alpha pure-leakage + base+k*alpha small bases)
cand13 = [k * A0 for k in range(1, 9)] + [b + k * A0 for b in BASES if b < 0.1 for k in ADD_K]
audit("theta13", 3 * A0, 0.0220, 0.0007, cand13)

# alpha_s = phi - 3/2  (space: (a+b*phi)/c, |a|,|b|<=8, 1<=c<=8, value in (0,1))
candS = []
for a in range(-8, 9):
    for b in range(-8, 9):
        for c in range(1, 9):
            v = (a + b * PHI) / c
            if 0 < v < 1: candS.append(v)
audit("alpha_s", PHI - 1.5, 0.1180, 0.0009, candS)

# tau/e = phi^8(phi^9-2)  (space: phi^a*(phi^b - c), 0<=a<=12, 1<=b<=12, 0<=c<=5, value in (100, 40000))
candT = []
for a in range(0, 13):
    for b in range(1, 13):
        for c in range(0, 6):
            v = PHI**a * (PHI**b - c)
            if 100 < v < 40000: candT.append(v)
audit("tau_e", PHI**8 * (PHI**9 - 2), 3477.228, 0.235, candT)

print("""
=== joint accounting (honest version) ===
per-observable corpus tries (append-only history): weinberg 4, theta12 1, theta13 1, alpha_s 2, tau_e 2
The five spaces above are INDEPENDENT spaces for INDEPENDENT observables under ONE shared rule system
(same alpha, same token grammar). Joint chance = product over observables of
p_i = (E_closer_i + 1) / |space within 50 sigma window| -- conservative; trials factor for
'which 5 of ~9 flavour observables get claimed' multiplies by C(9,5)=126 at most.""")
