# Registered falsifiable predictions from a single-coupling counting framework

**Pak Yu Hui** (Independent Researcher / Computational Physicist)
ORCID: 0009-0002-2222-3339 · Contact: matt.hui.py@gmail.com · Deposited: 2026-06-12 · License: CC-BY 4.0
DOI: 10.5281/zenodo.20677329 (https://doi.org/10.5281/zenodo.20677329)

## Summary

This note registers, with explicit kill conditions, the predictions of a phenomenological
framework in which flavour-sector observables take the closed form

> **X = X₀ + n·α(μ_X)**

where X₀ is a simple base value (a rational number, or a low-degree expression in the golden
ratio φ), n is an integer fixed by a counting rule (not fitted), and α is the fine-structure
constant evaluated at the observable's own scale. There are **zero continuous free parameters**.
Full theoretical context is deliberately kept out of this note; the point of this deposit is to
place the numbers, the dates, and the reproduction code on the public record **before** the
relevant experimental analyses appear. Everything quoted below is reproducible to 30 digits by
running the scripts in `scripts/` (Python, mpmath; see README).

## 1. Already-matched constants (zero fitted parameters; PDG 2024 / CODATA)

| Observable | Formula | Predicted | Measured | Pull |
|---|---|---|---|---|
| sin²θ_W (at M_Z) | (3/13)·(1 + α(M_Z)/4) | 0.2312201 | 0.23122 ± 0.00004 | **0.003σ** |
| sin²θ₁₂ (solar) | 3/10 + α | 0.307297 | 0.307 ± 0.013 | **0.023σ** |
| α_s(M_Z) | φ − 3/2 | 0.118034 | 0.1180 ± 0.0009 | 0.04σ |
| sin²θ₁₃ | 3α | 0.021892 | 0.0220 ± 0.0007 | 0.15σ |
| m_τ/m_e | φ⁸(φ⁹ − 2) | 3477.043 | 3477.228 ± 0.235 | −0.79σ |

These five are sub-σ. They are matches to already-measured values, and we treat them as such:
a full look-elsewhere accounting (explicit candidate spaces per observable, the complete
exploration history, every trials factor we could identify) gives a joint chance probability of
roughly 2–3 × 10⁻⁵. No single row is a miracle; the pattern — five independent observables, one
shared grammar, one shared constant α — is the evidence. The decisive tests are the forward
predictions below.

## 2. Prediction A — a 263.74 MeV pseudoscalar, the **waxion** (fastest test)

We refer to this state as the **waxion** (the w-axis pseudoscalar of the framework's dark
substrate dimension).

> **m = 263.74 ± 0.5 MeV (locked by the framework, not a scan parameter)**
> **g_aγγ = 2.019 × 10⁻⁴ GeV⁻¹ · cτ = 53 μm (displaced diphoton vertex) · BR(γγ) = 1**

- Status (limits audited 2026-06-12): not excluded. The strongest published limit at this mass
  is BESIII J/ψ→γa(→γγ), g < 3.55 × 10⁻⁴ GeV⁻¹. Beam-dump experiments are insensitive here
  (the decay is prompt on their scales); SN1987A constraints do not reach this mass/coupling
  region; kaon decay channels have no photophilic recast.
- A distinctive companion signature: the coupling is photon-only, so the framework predicts a
  3γ resonance with **no** corresponding Z→γγ signal at any luminosity.
- **Kill conditions (registered now):**
  (i) any diphoton scan covering 263.74 ± 0.5 MeV at sensitivity ≤ 2 × 10⁻⁴ GeV⁻¹ with no bump
  kills the primary coupling;
  (ii) the most likely near-term decider is the Belle II full-luminosity 3γ analysis
  (≈ 862 fb⁻¹ recorded as of 2026-06; the published 2020 analysis used 445 pb⁻¹);
  (iii) clearing the remaining open band kills the visible decay channel entirely.

## 3. Prediction B — the atmospheric mixing angle (the sharpest theoretical bet)

> **sin²θ₂₃ = 1/2 + n·α with n ∈ {3, 6, 8} only:**
> **0.5219 or 0.5438 or 0.5584 — and n = 7 (0.5511) is forbidden.**

- Current global fits (σ ≈ 0.015–0.02, octant unresolved) cannot separate adjacent values of n;
  a measurement at σ(sin²θ₂₃) ≲ 0.004 (JUNO with atmospherics, DUNE, Hyper-K; ~2030+) can.
- We state plainly: 0.5511 (the forbidden value) is *nearest the central value of some current
  fits*. The counting rule forbids the best-fitting value — the opposite of accommodation.
- **Kill condition:** a confirmed sin²θ₂₃ = 0.5511 ± 0.004 falsifies the counting rule outright.
  A confirmed 0.5438 or 0.5584 lands a parameter-free prediction inside a sub-percent window.

## 4. Prediction C — the solar angle at JUNO precision

> **sin²θ₁₂ = 0.307297**, to be compared with JUNO's final precision (σ ≈ 0.002, ~2030).

- Honesty marker: relative to JUNO's *first* release (0.3092 ± 0.0087, against which this sits
  at −0.22σ) this is a postdiction — the formula's record postdates that release. Relative to
  JUNO's final precision it is a genuine forward prediction, frozen as of this deposit.
- **Kill condition:** a JUNO final central value outside 0.3073 ± 0.002.

## 4.5 Committed further predictions (content withheld, existence registered)

Beyond the three predictions above, the framework's internal register holds further quantitative
predictions — including a dark-sector mass ladder and a neutrino-mass sum — whose derivations are
not yet at the disclosure standard of this note. Their exact content as of this date is committed
via SHA-256 digests in `HASHES.txt` (a cryptographic commitment: when disclosed in the full
manuscripts, the published files will reproduce these digests, proving the values were fixed no
later than 2026-06-12).

## 5. What this framework is and is not (one paragraph)

The underlying framework is unconventional: it treats the fine-structure constant as the
universal cost of a single substrate exchange and obtains the integers n from representation
counting; its geometric layer is a golden-ratio (Fibonacci / cut-and-project) structure on a
torus, from which several exact spectral identities follow (e.g. the dominant spectral gap of
the golden chain has integrated density of states exactly φ⁻³ = 2(φ − 3/2), which is the α_s
row above). Two full manuscripts with derivations, adversarial self-audits, and a register of
retracted claims are in preparation; their content as of this date is fixed by the SHA-256
digests in `HASHES.txt`. We are aware that some of the framework's premises depart from
standard assumptions. This note does not ask the reader to accept any premise — only to note
the dated numbers above and hold us to the kill conditions.

## 6. Reproduction

```
pip install mpmath numpy matplotlib
python3 scripts/flavour_constants.py     # Section 1 table, 30 digits
python3 scripts/pseudoscalar_coupling.py # Prediction A: mass, coupling, lifetime chain
python3 scripts/theta23_bet.py           # Prediction B: allowed set vs current fits
python3 scripts/make_figures.py          # all figures
```

Every script prints the claim it checks and annotates expected outputs. Fifteen further
derivation scripts (spectral identities, discriminator tables, stability computations) are
withheld pending the full manuscripts; they are included in this deposit individually
encrypted (`engine/`, one passphrase per file) with plaintext SHA-256 digests committed in
`HASHES.txt` — passphrases are released selectively, per manuscript, or in full upon
experimental verification.
