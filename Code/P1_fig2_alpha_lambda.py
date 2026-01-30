#!/usr/bin/env python3
"""
Paper 1 - Figure: α(λ) = -1/2 - λ
Kaelion Correspondence - Main Result

Author: Erick Francisco Pérez Eugenio
Date: January 2026
"""

import numpy as np
import matplotlib.pyplot as plt

# ============================================================
# EXPERIMENTAL DATA (from all_experiments_data_FINAL.json)
# ============================================================

data = {
    'Integrable': {
        'lambda': 0.000,
        'lambda_err': 0.000,
        'alpha': -0.500,
        'color': '#2ecc71',  # green
        'marker': 's'
    },
    'Floquet\n(Prethermal)': {
        'lambda': 0.004,
        'lambda_err': 0.0004,
        'alpha': -0.504,
        'color': '#9b59b6',  # purple
        'marker': 'd'
    },
    'SYK': {
        'lambda': 0.890,
        'lambda_err': 0.221,
        'alpha': -1.390,
        'color': '#e74c3c',  # red
        'marker': '^'
    },
    'Kicked Ising': {
        'lambda': 1.000,
        'lambda_err': 0.000,
        'alpha': -1.500,
        'color': '#3498db',  # blue
        'marker': 'o'
    }
}

# ============================================================
# THEORETICAL PREDICTION
# ============================================================

lambda_theory = np.linspace(0, 1, 100)
alpha_theory = -0.5 - lambda_theory

# ============================================================
# CREATE FIGURE
# ============================================================

fig, ax = plt.subplots(figsize=(10, 7))

# Plot theoretical line
ax.plot(lambda_theory, alpha_theory, 'k-', linewidth=2, 
        label=r'Theory: $\alpha(\lambda) = -\frac{1}{2} - \lambda$', zorder=1)

# Plot shaded regions
ax.axhspan(-0.55, -0.45, alpha=0.15, color='green', label='LQG regime')
ax.axhspan(-1.55, -1.45, alpha=0.15, color='blue', label='Holographic regime')

# Plot experimental points
for name, d in data.items():
    ax.errorbar(d['lambda'], d['alpha'], 
                xerr=d['lambda_err'] if d['lambda_err'] > 0.01 else None,
                fmt=d['marker'], markersize=14, color=d['color'],
                markeredgecolor='black', markeredgewidth=1.5,
                capsize=5, capthick=2, elinewidth=2,
                label=f"{name}: λ={d['lambda']:.3f}", zorder=3)

# Reference lines
ax.axhline(y=-0.5, color='green', linestyle='--', alpha=0.5, linewidth=1)
ax.axhline(y=-1.5, color='blue', linestyle='--', alpha=0.5, linewidth=1)

# Annotations
ax.annotate(r'$\alpha_{LQG} = -\frac{1}{2}$', xy=(0.02, -0.5), xytext=(0.15, -0.35),
            fontsize=12, color='darkgreen',
            arrowprops=dict(arrowstyle='->', color='darkgreen', alpha=0.7))

ax.annotate(r'$\alpha_{Holo} = -\frac{3}{2}$', xy=(0.98, -1.5), xytext=(0.75, -1.65),
            fontsize=12, color='darkblue',
            arrowprops=dict(arrowstyle='->', color='darkblue', alpha=0.7))

# Labels and title
ax.set_xlabel(r'Information Accessibility Parameter $\lambda$', fontsize=14)
ax.set_ylabel(r'Logarithmic Correction $\alpha$', fontsize=14)
ax.set_title('The Kaelion Correspondence: Experimental Verification\n' + 
             r'$\alpha(\lambda) = -\frac{1}{2} - \lambda$', fontsize=16, fontweight='bold')

# Limits
ax.set_xlim(-0.05, 1.05)
ax.set_ylim(-1.7, -0.3)

# Grid
ax.grid(True, alpha=0.3, linestyle='-')
ax.set_axisbelow(True)

# Legend
ax.legend(loc='upper right', fontsize=10, framealpha=0.95)

# Add text box with key result
textstr = '\n'.join([
    'IBM Quantum Hardware',
    'Backends: ibm_fez, ibm_torino',
    'Shots: 4096 per circuit',
    'All points satisfy α = -½ - λ'
])
props = dict(boxstyle='round', facecolor='wheat', alpha=0.8)
ax.text(0.03, 0.03, textstr, transform=ax.transAxes, fontsize=9,
        verticalalignment='bottom', bbox=props)

plt.tight_layout()

# Save figure
plt.savefig('Figure2_Alpha_Lambda.png', dpi=300, bbox_inches='tight')
plt.savefig('Figure2_Alpha_Lambda.pdf', bbox_inches='tight')

print("Figures saved:")
print("  - Figure2_Alpha_Lambda.png")
print("  - Figure2_Alpha_Lambda.pdf")

plt.show()
