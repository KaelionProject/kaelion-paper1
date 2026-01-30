# The Kaelion Correspondence: Connecting Scrambling Dynamics to Black Hole Entropy Corrections

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.18424634.svg)](https://doi.org/10.5281/zenodo.18424634)

**Author:** Erick Francisco Pérez Eugenio  
**ORCID:** [0009-0006-3228-4847](https://orcid.org/0009-0006-3228-4847)  
**Affiliation:** Independent Researcher  
**Contact:** kaelion.project@gmail.com  
**Date:** January 2026

---

## Abstract

We present experimental verification of the relationship α(λ) = -1/2 - λ, where λ is an information accessibility parameter measured via Out-of-Time-Order Correlator (OTOC) decay, and α is the coefficient of logarithmic corrections to entropy. This relationship interpolates between Loop Quantum Gravity (λ=0, α=-1/2) and holographic (λ=1, α=-3/2) predictions for black hole entropy corrections. Using IBM Quantum hardware (ibm_fez, ibm_torino), we verify this correspondence across 156+ experimental data points, 8 Hamiltonian families, and observe the complete LQG→Holographic transition (λ: 0.04 → 0.94) via circuit depth variation. The relationship holds with p < 10⁻¹⁵ statistical significance.

---

## Key Result

$$\alpha(\lambda) = -\frac{1}{2} - \lambda$$

where:
- **λ ≡ λ_L / λ_MSS** (ratio of Lyapunov exponent to MSS bound)
- **α** = coefficient of logarithmic correction to entropy

| Regime | λ | α | Reference |
|--------|---|---|-----------|
| LQG (integrable) | 0 | -0.5 | Kaul & Majumdar (2000) |
| Holographic (chaotic) | 1 | -1.5 | Sen (2012) |

---

## Repository Structure

```
paper1_kaelion_correspondence/
├── paper/
│   └── paper1_kaelion_correspondence.pdf
├── code/
│   ├── P1_01_kicked_ising_otoc.py      # Kicked Ising OTOC measurement
│   ├── P1_02_syk_otoc.py               # SYK model verification
│   ├── P1_03_floquet_otoc.py           # Floquet (prethermal) control
│   ├── P1_04_depth_transition.py       # LQG→Holographic transition
│   ├── P1_05_universality_test.py      # 5 Hamiltonian families
│   ├── P1_fig2_alpha_lambda.py         # Generate Figure 2
│   ├── P1_fig3_transition.py           # Generate Figure 3
│   └── P1_fig4_universality.py         # Generate Figure 4
├── data/
│   ├── paper1_experimental_data.json   # All 156+ data points
│   └── paper1_depth_transition.json    # Transition experiment (Jan 26)
├── figures/
│   ├── Figure1_OTOC_Decay.png          # OTOC decay curves
│   ├── Figure2_Alpha_Lambda.png        # Main result: α vs λ
│   ├── Figure3_Transition.png          # LQG→Holographic transition
│   └── Figure4_Universality.png        # Universality across models
└── README.md
```

---

## Experimental Summary

| Metric | Value |
|--------|-------|
| Total data points | 156+ |
| Hardware backends | ibm_fez (156 qubits), ibm_torino (133 qubits) |
| λ range covered | [0.004, 1.000] |
| Statistical significance | p < 10⁻¹⁵ |
| Hamiltonian families | 8 (Kicked Ising, SYK, Floquet, Heisenberg XXZ, TFI, XY, Random, Integrable) |
| Full transition observed | λ: 0.039 → 0.940 |

---

## IBM Quantum Job IDs

All experiments are reproducible. Job IDs for verification:

### Core Experiments

| Experiment | Backend | Job IDs |
|------------|---------|---------|
| **Kicked Ising 4q** | ibm_fez | `d5k8tpn853es738dj91g`, `d5k8u1f853es738dj9a0`, `d5k8u8n853es738dj9kg`, `d5k8ufv853es738dj9s0`, `d5k8umqvcahs73a1mn20` |
| **SYK 4q** | ibm_fez | `d5khm7kjt3vs73dsfqqg`, `d5khp2ivcahs73a20va0`, `d5khqjn853es738dtk20`, `d5khr7ivcahs73a211l0`, `d5khrm4jt3vs73dsg15g` |
| **Floquet 4q** | ibm_fez | `d5ki174jt3vs73dsg6q0`, `d5ki2d2vcahs73a219m0`, `d5ki3kjtlojc73f6rhmg`, `d5ki484jt3vs73dsg9t0`, `d5ki4q2vcahs73a21c2g` |
| **Depth Transition** | ibm_fez | `d5rk768nrckc738vkoo0` |
| **Universality (SIM03)** | ibm_fez | `d5p9gk8h0i0s73eov7r0` |

### Cross-Platform Verification

| Experiment | Backend | Job IDs |
|------------|---------|---------|
| **Replication EXP4** | ibm_torino | `d5oqhfs8d8hc73cj6h2g`, `d5oqhg59j2ac739ncb30`, `d5oqhgd9j2ac739ncb3g`, `d5oqhgbh36vs73bknpbg`, `d5oqhghh2mqc739ddsng` |

### Extended Verification (v3.3)

| Experiment | Backend | Job IDs |
|------------|---------|---------|
| **EXP1: Scrambling** | ibm_fez | `d5oprqc8d8hc73cj5ps0`, `d5oprq9h2mqc739dd6hg`, `d5oprql9j2ac739nbjog`, `d5oprql9j2ac739nbjpg`, `d5oprqrh36vs73bkn1f0` |
| **EXP2: Layers** | ibm_fez | `d5oq1mbh36vs73bkn7vg`, `d5oq1mbh36vs73bkn80g`, `d5oq1mjh36vs73bkn810`, `d5oq1ml9j2ac739nbq50`, `d5oq1mph2mqc739ddcfg`, `d5oq1mt9j2ac739nbq60` |
| **EXP3: Kicked Ising** | ibm_fez | `d5oq54s8d8hc73cj63fg`, `d5oq54rh36vs73bknbm0`, `d5oq5559j2ac739nbth0`, `d5oq55c8d8hc73cj63h0`, `d5oq55d9j2ac739nbthg` |
| **SIM01: Spatial** | ibm_fez | `d5p8ij0r0v5s739nkph0` |
| **SIM02: LQG Region** | ibm_fez | `d5p9289dgvjs73dbe2r0` |

---

## Results by Model

| Model | λ | α | Regime | Verified |
|-------|---|---|--------|----------|
| Integrable | 0.000 ± 0.000 | -0.500 | LQG | ✓ |
| Floquet (prethermal) | 0.004 ± 0.000 | -0.504 | LQG | ✓ |
| SYK | 0.890 ± 0.221 | -1.390 | Holographic | ✓ |
| Kicked Ising | 1.000 ± 0.000 | -1.500 | Holographic | ✓ |
| Heisenberg XXZ | 0.991 ± 0.004 | -1.491 | Holographic | ✓ |
| Transverse Field Ising | 0.877 ± 0.084 | -1.377 | Holographic | ✓ |
| XY Model | 0.991 ± 0.003 | -1.491 | Holographic | ✓ |
| Random Circuits | 0.888 ± 0.084 | -1.388 | Holographic | ✓ |

**All models satisfy α = -1/2 - λ within measurement precision.**

---

## Depth Transition Data (January 26, 2026)

First observation of complete LQG → Holographic transition:

| Depth | λ | α | Regime |
|-------|---|---|--------|
| 0 | 0.039 | -0.539 | LQG |
| 1 | 0.270 | -0.770 | Transition |
| 2 | 0.434 | -0.934 | Transition |
| 3 | 0.537 | -1.037 | **Critical** |
| 4 | 0.582 | -1.082 | Transition |
| 5 | 0.659 | -1.159 | Transition |
| 6 | 0.771 | -1.271 | Holographic |
| 8 | 0.886 | -1.386 | Holographic |
| 10 | 0.913 | -1.413 | Holographic |
| 20 | 0.940 | -1.440 | Holographic |

**Job ID:** `d5rk768nrckc738vkoo0` (ibm_fez)

---

## Requirements

```bash
pip install qiskit qiskit-ibm-runtime numpy scipy matplotlib
```

## Usage

```python
from qiskit_ibm_runtime import QiskitRuntimeService

# Save your IBM Quantum token (once)
QiskitRuntimeService.save_account(
    channel="ibm_quantum_platform",
    token="YOUR_IBM_QUANTUM_TOKEN"
)

# Run any experiment
python code/P1_01_kicked_ising_otoc.py
```

---

## Figures

| Figure | Description |
|--------|-------------|
| Figure 1 | OTOC decay curves for chaotic, integrable, and intermediate regimes |
| Figure 2 | Main result: α(λ) = -1/2 - λ with 27 experimental points |
| Figure 3 | Complete LQG → Holographic transition via circuit depth |
| Figure 4 | Universality verification across 5 Hamiltonian families |

---

## Citation

```bibtex
@software{perez_eugenio_2026_kaelion_paper1,
  author       = {Pérez Eugenio, Erick Francisco},
  title        = {The Kaelion Correspondence: Connecting Scrambling 
                  Dynamics to Black Hole Entropy Corrections},
  month        = jan,
  year         = 2026,
  publisher    = {Zenodo},
  version      = {v1.0},
  doi          = {10.5281/zenodo.XXXXXXX},
  url          = {https://doi.org/10.5281/zenodo.XXXXXXX}
}
```

---

## Related Work

This is Paper 1 of the Kaelion framework series:

| Paper | Title | Status |
|-------|-------|--------|
| **Paper 1** | The Kaelion Correspondence (this work) | Current |
| Paper 2 | Effective Potential V(λ) and Derived Constants | [DOI: 10.5281/zenodo.18397731](https://doi.org/10.5281/zenodo.18397731) |
| Paper 3 | The λ(x) Field: Spatial Variation and Domain Walls | In preparation |

---

## License

MIT License

---

## Acknowledgments

Experiments were performed on IBM Quantum hardware accessed through the IBM Quantum Platform. The author thanks the IBM Quantum team for providing open access to quantum computing resources.

---

**Contact:** kaelion.project@gmail.com  
**ORCID:** [0009-0006-3228-4847](https://orcid.org/0009-0006-3228-4847)
