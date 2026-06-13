# make_figures.py — submission figures (2026-06-12)
# Four figures; every number is regenerated from registered values (sources noted per panel):
#   F1 constants pull plot (six rows; Cabibbo marked as inherited)
#   F2 theta23 allowed set vs global fits + JUNO/DUNE-era precision band
#   F3 substrate spectrum IDS / gap ladder (eigh N=2584, J_A/J_B=phi^2)
#   F4 ALP exclusion overlay at 264 MeV (audited values; schematic per-mass-point)
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os

OUT = './figures_out'
os.makedirs(OUT, exist_ok=True)
PHI = (1 + 5**0.5) / 2
ALPHA = 0.0072973525693

# ---------------- F1: pull plot ----------------
rows = [  # (label, pull σ, class)
    (r'$\sin^2\theta_W$', 0.003, 'fw'),
    (r'$\sin^2\theta_{12}$', 0.023, 'fw'),
    (r'$\alpha_s$', 0.04, 'fw'),
    (r'$\sin^2\theta_{13}$', 0.15, 'fw'),
    (r'$m_\tau/m_e$', -0.79, 'fw'),
    (r'Cabibbo (GST, inherited)', 1.0, 'inh'),
]
fig, ax = plt.subplots(figsize=(6, 3.2))
y = np.arange(len(rows))[::-1]
for yi, (lab, pull, cls) in zip(y, rows):
    color = 'C0' if cls == 'fw' else 'C7'
    ax.barh(yi, pull, height=0.55, color=color, alpha=0.85)
    ax.text(pull + (0.06 if pull >= 0 else -0.06), yi, f'{pull:+.3g}σ',
            va='center', ha='left' if pull >= 0 else 'right', fontsize=8)
ax.axvline(0, color='k', lw=0.8)
for s in (-1, 1):
    ax.axvline(s, color='gray', lw=0.6, ls=':')
ax.set_yticks(y); ax.set_yticklabels([r[0] for r in rows], fontsize=9)
ax.set_xlabel('pull (σ, PDG 2024 / CODATA)'); ax.set_xlim(-1.6, 1.6)
ax.set_title('Framework values vs experiment (zero fitted parameters)', fontsize=9)
fig.tight_layout(); fig.savefig(f'{OUT}/P1_fig1_pulls.pdf'); fig.savefig(f'{OUT}/P1_fig1_pulls.png', dpi=150)
plt.close(fig); print('F1 done')

# ---------------- F2: θ₂₃ bet ----------------
fits = [  # (label, central, +err, -err)
    ('NuFit 6.0 (NO, w/o SK)', 0.561, 0.012, 0.015),
    ('lower-octant-class fit', 0.533, 0.018, 0.018),
    ('superseded 5.1-era input', 0.5494, 0.0195, 0.0195),
]
fig, ax = plt.subplots(figsize=(6, 3.4))
for i, (lab, c, ep, em) in enumerate(fits):
    ax.errorbar(c, i, xerr=[[em], [ep]], fmt='o', color='k', ms=4, capsize=3)
    ax.text(0.502, i + 0.16, lab, fontsize=7.5, color='0.25')
for n, col in [(3, 'C0'), (6, 'C0'), (8, 'C0'), (7, 'C3')]:
    x = 0.5 + n * ALPHA
    ax.axvline(x, color=col, lw=1.4, ls='-' if n != 7 else '--')
    ax.text(x, 2.75, f'n={n}', ha='center', fontsize=9,
            color=col, fontweight='bold' if n == 7 else 'normal')
# future precision band around an arbitrary allowed example (illustration of separability)
ax.fill_betweenx([-0.5, 2.6], 0.5 + 6*ALPHA - 0.004, 0.5 + 6*ALPHA + 0.004,
                 color='C2', alpha=0.15)
ax.text(0.5 + 6*ALPHA, -0.42, 'JUNO/DUNE-era σ≈0.004\n(band shown at n=6 for scale)',
        ha='center', fontsize=7, color='C2')
ax.set_xlim(0.50, 0.585); ax.set_ylim(-0.55, 3.0)
ax.set_yticks([])
ax.set_xlabel(r'$\sin^2\theta_{23} = 1/2 + n\alpha$')
ax.set_title('The registered bet — n ∈ {3,6,8} allowed, n=7 forbidden', fontsize=9)
fig.tight_layout(); fig.savefig(f'{OUT}/P1_fig2_theta23_bet.pdf'); fig.savefig(f'{OUT}/P1_fig2_theta23_bet.png', dpi=150)
plt.close(fig); print('F2 done')

# ---------------- F3: substrate spectrum IDS / gap ladder ----------------
# Fibonacci word (A majority/strong), N=2584; hopping chain, eigh (per HANDOFF gotcha: NOT trace map)
w = 'A'
while len(w) < 2584:
    w = ''.join('AB' if ch == 'A' else 'A' for ch in w)
w = w[:2584]
JA, JB = PHI**2, 1.0   # J_A/J_B = φ² exact, majority(A)-strong
J = np.array([JA if ch == 'A' else JB for ch in w[:-1]])
N = 2584
H = np.zeros((N, N))
idx = np.arange(N - 1)
H[idx, idx + 1] = J; H[idx + 1, idx] = J
E = np.linalg.eigvalsh(H)
ids = np.arange(1, N + 1) / N
fig, ax = plt.subplots(figsize=(6, 3.6))
ax.step(E, ids, where='post', lw=0.7, color='C0')
for (label, ids_val, name) in [((-1, 2), -1 + 2/PHI, 'dominant (−1,2): IDS = φ⁻³ = 2α_s'),
                               ((1, -1), 1 - 1/PHI, 'giant (1,−1)')]:
    ax.axhline(ids_val, color='C3', lw=0.8, ls=':')
    ax.text(E.min(), ids_val + 0.012, name, fontsize=7.5, color='C3')
ax.set_xlabel('E (units of J_B)'); ax.set_ylabel('IDS')
ax.set_title('Substrate chain spectrum (N=2584, J_A/J_B=φ², eigh)', fontsize=9)
fig.tight_layout(); fig.savefig(f'{OUT}/P2_fig1_spectrum_ids.pdf'); fig.savefig(f'{OUT}/P2_fig1_spectrum_ids.png', dpi=150)
plt.close(fig)
# sanity: dominant gap IDS hits φ⁻³ — find plateau nearest 0.2361
target = PHI**-3
gaps = np.diff(E)
k = np.argsort(gaps)[::-1][:12]
plateau_ids = ids[k]
nearest = plateau_ids[np.argmin(np.abs(plateau_ids - target))]
print(f'F3 done; largest-gap IDS nearest φ⁻³: {nearest:.6f} vs {target:.6f} (Δ={abs(nearest-target):.2e}) [must be ~1e-4]')

# ---------------- F4: ALP overlay @264 MeV ----------------
fig, ax = plt.subplots(figsize=(5.4, 3.4))
limits = [  # (name, g_limit, excluded above?)
    ('BESIII J/ψ→γa(γγ) 2024', 3.55e-4),
    ('Belle II 3γ (445 pb⁻¹)', 9.4e-4),
]
limits = [('BESIII 2024\nJ/ψ→γa(γγ)', 3.55e-4), ('Belle II 3γ\n(445 pb⁻¹)', 9.4e-4)]
xpos = [0, 1.5]
for x, (name, g) in zip(xpos, limits):
    ax.bar(x, 1e-2 - g, bottom=g, width=0.8, color='C7', alpha=0.4)
    ax.text(x, 1.25e-2, name, ha='center', va='bottom', fontsize=6.8, color='0.2')
    ax.hlines(g, x - 0.4, x + 0.4, color='k', lw=1.2)
ax.axhspan(1e-6 * 0.5, 2e-6, color='C7', alpha=0.25)
ax.text(0.5, 1.1e-6, 'beam-dump ceiling ~2×10⁻⁶ (prompt-decay blind above)', ha='center', fontsize=6.5, color='0.3')
for (g, name, col) in [(2.019e-4, 'C6 (canonical): 2.019×10⁻⁴', 'C3'),
                       (1.1e-4, 'C5 variant', 'C1'), (6.4e-5, 'C4 variant', 'C1')]:
    ax.axhline(g, color=col, lw=1.3, ls='-' if col == 'C3' else '--', xmax=0.72)
    ax.text(2.45, g, name, fontsize=7.5, color=col, va='center',
            bbox=dict(fc='white', ec='none', pad=0.5))
ax.set_yscale("log"); ax.set_ylim(5e-7, 6e-2); ax.set_xlim(-0.6, 4.6)
ax.set_xticks([])
ax.set_ylabel(r'$g_{a\gamma\gamma}$ (GeV$^{-1}$)')
ax.set_title('Limits at m_a = 263.74 MeV\n(audited 2026-06-12; schematic per-mass-point)', fontsize=8.5)
fig.tight_layout(); fig.savefig(f'{OUT}/P2_fig2_alp_overlay.pdf'); fig.savefig(f'{OUT}/P2_fig2_alp_overlay.png', dpi=150)
plt.close(fig); print('F4 done')
print('ALL FIGURES OK ->', OUT)
