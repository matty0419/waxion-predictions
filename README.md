# Registered falsifiable predictions — reproduction package

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20677329.svg)](https://doi.org/10.5281/zenodo.20677329)


**Pak Yu Hui** (Independent Researcher / Computational Physicist)
ORCID: [0009-0002-2222-3339](https://orcid.org/0009-0002-2222-3339) · matt.hui.py@gmail.com
Deposited 2026-06-12 · License CC-BY 4.0

## Start here

**`REGISTERED_PREDICTIONS.md`** — a self-contained note (10-minute read): five already-matched
flavour constants with zero fitted parameters, and three forward predictions with explicit kill
conditions, registered before the relevant experimental analyses are public. The headline:

- **A 263.74 MeV pseudoscalar — the waxion** (mass locked, g_aγγ = 2.019×10⁻⁴ GeV⁻¹, cτ = 53 μm) — testable
  by the Belle II full-luminosity three-photon analysis, dataset already recorded.
- **sin²θ₂₃ = 1/2 + nα with n ∈ {3,6,8} only; n = 7 forbidden** — the rule forbids the value
  nearest some current fits.
- **sin²θ₁₂ = 0.307297** at JUNO final precision.

## Reproduction

Requirements: Python ≥ 3.9, `pip install mpmath numpy matplotlib`. Every script prints the claim
it verifies and annotates expected outputs ("must be ...").

```
python3 scripts/flavour_constants.py      # the constants table + theta23 scan
python3 scripts/pseudoscalar_coupling.py  # prediction A: coupling/lifetime, one chain
python3 scripts/theta23_bet.py            # prediction B: allowed set, exclusion ground
python3 scripts/make_figures.py           # all figures (also in figures/)
```

## Script manifest

| Script | What it checks |
|---|---|
| `flavour_constants.py` | the full constants table (30 digits) + θ₂₃ scan |
| `pseudoscalar_coupling.py` | the 263.74 MeV prediction: mass, coupling, width, cτ from one chain |
| `theta23_bet.py` | the n ∈ {3,6,8} bet table and the structural ground for excluding n = 7 |
| `lookelsewhere_audit.py` | the trials-factor accounting behind the joint p ≈ 2–3×10⁻⁵ |
| `make_figures.py` | all figures (regenerated from the registered values) |

Fifteen further derivation scripts (spectral identities, discriminator tables, stability
computations) are withheld pending the full manuscripts. Each is deposited here in
**individually encrypted** form under `engine/` (AES-256-CBC, PBKDF2, one passphrase per file);
plaintext and ciphertext SHA-256 digests are committed in `HASHES.txt`. Passphrases are
released selectively to engaging researchers, per result as the corresponding manuscript
appears, or in full upon experimental verification — whichever comes first. To decrypt a
released file:

```
openssl enc -d -aes-256-cbc -pbkdf2 -iter 600000 -in engine/<file>.enc -out <file>
```

The file names themselves stake the topic claims (e.g. a derived coupling ratio, a spinor
charge count, a radius stabilization); their content is fixed as of this date.

## Integrity record

`HASHES.txt` — SHA-256 digests of the project's internal records: the full append-only formula
corpus (528 entries including retired/failed claims), the adversarial audit and retraction
documents, and two manuscripts in preparation. Those files are not part of this deposit, but
their digests fix their content as of this date; they will accompany a later version of this
record and are available on reasonable request.

## Honesty statement

The underlying framework departs from standard assumptions (this is stated, not hidden, in the
note's §5). Nothing here asks the reader to accept a premise: the deposit consists of dated
numbers, kill conditions, and code that reproduces every claim to 30 digits. Computational
tooling, including AI assistance, is used extensively for verification and drafting; every
quoted number is machine-checkable from the scripts above, which is the standard this deposit
asks to be judged by.
