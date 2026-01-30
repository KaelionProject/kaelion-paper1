#!/usr/bin/env python3
"""
Paper 1 - Figure 3: LQG → Holographic Transition
Complete transition observed via circuit depth

Data from: kaelion_depth_transition_20260126_124925.json
Job ID: d5rk768nrckc738vkoo0
Backend: ibm_fez

Author: Erick Francisco Pérez Eugenio
Date: January 2026
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# ============================================================
# DATA FROM JAN 26, 2026 EXPERIMENT
# ============================================================

data = [
    {"depth": 0, "lambda": 0.039, "alpha": -0.539, "regime": "LQG"},
    {"depth": 1, "lambda": 0.270, "alpha": -0.770, "regime": "Transition"},
    {"depth": 2, "lambda": 0.434, "alpha": -0.934, "regime": "Transition"},
    {"depth": 3, "lambda": 0.537, "alpha": -1.037, "regime": "Critical"},
    {"depth": 4, "lambda": 0.582, "alpha": -1.082, "regime": "Transition"},
    {"depth": 5, "lambda": 0.659, "alpha": -1.159, "regime": "Transition"},
    {"depth": 6, "lambda": 0.771, "alpha": -1.271, "regime": "Holographic"},
    {"depth": 8, "lambda": 0.886, "alpha": -1.386, "regime": "Holographic"},
    {"depth": 10, "lambda": 0.913, "alpha": -1.413, "regime": "Holographic"},
    {"depth": 12, "lambda": 0.897, "alpha": -1.397, "regime": "Holographic"},
    {"depth": 14, "lambda": 0.913, "alpha": -1.413, "regime": "Holographic"},
    {"depth": 16, "lambda": 0.904, "alpha": -1.404, "regime": "Holographic"},
    {"depth": 18, "lambda": 0.943, "alpha": -1.443, "regime": "Holographic"},
    {"depth": 20, "lambda": 0.940, "alpha": -1.440, "regime": "Holographic"},
]

depths = np.array([d["depth"] for d in data])
lambdas = np.array([d["lambda"] for d in data])
alphas = np.array([d["alpha"] for d in data])
regimes = [d["regime"] for d in data]

# Colors by regime
colors = []
for r in regimes:
    if r == "LQG":
        colors.append('#2ecc71')  # green
    elif r == "Critical":
        colors.append('#e74c3c')  # red
    elif r == "Holographic":
        colors.append('#3498db')  # blue
    else:
        colors.append('#f39c12')  # orange (transition)

# ============================================================
# CREATE FIGURE
# ============================================================

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# --- LEFT PANEL: λ vs Depth ---
ax1 = axes[0]

# Plot data points
for i, (d, l, c) in enumerate(zip(depths, lambdas, colors)):
    ax1.scatter(d, l, c=c, s=120, edgecolors='black', linewidths=1.5, zorder=5)

# Connect with line
ax1.plot(depths, lambdas, 'k-', alpha=0.3, linewidth=1.5, zorder=1)

# Regime shading
ax1.axhspan(0, 0.3, alpha=0.1, color='green', label='LQG regime (λ < 0.3)')
ax1.axhspan(0.7, 1.0, alpha=0.1, color='blue', label='Holographic regime (λ > 0.7)')

# Critical point annotation
ax1.axhline(y=0.5, color='red', linestyle='--', alpha=0.5, linewidth=1)
ax1.annotate('Critical (λ = 0.5)', xy=(3, 0.537), xytext=(6, 0.45),
            fontsize=10, color='red',
            arrowprops=dict(arrowstyle='->', color='red', alpha=0.7))

# Labels
ax1.set_xlabel('Circuit Depth (Floquet periods)', fontsize=12)
ax1.set_ylabel(r'Information Accessibility $\lambda$', fontsize=12)
ax1.set_title('LQG → Holographic Transition\nvia Time Evolution', fontsize=14, fontweight='bold')

ax1.set_xlim(-1, 21)
ax1.set_ylim(-0.05, 1.05)
ax1.legend(loc='lower right', fontsize=9)
ax1.grid(True, alpha=0.3)

# --- RIGHT PANEL: α vs Depth ---
ax2 = axes[1]

# Plot data points
for i, (d, a, c) in enumerate(zip(depths, alphas, colors)):
    ax2.scatter(d, a, c=c, s=120, edgecolors='black', linewidths=1.5, zorder=5)

# Connect with line
ax2.plot(depths, alphas, 'k-', alpha=0.3, linewidth=1.5, zorder=1)

# Theoretical limits
ax2.axhline(y=-0.5, color='green', linestyle='--', alpha=0.7, linewidth=1.5, label=r'$\alpha_{LQG} = -1/2$')
ax2.axhline(y=-1.5, color='blue', linestyle='--', alpha=0.7, linewidth=1.5, label=r'$\alpha_{Holo} = -3/2$')

# Labels
ax2.set_xlabel('Circuit Depth (Floquet periods)', fontsize=12)
ax2.set_ylabel(r'Logarithmic Correction $\alpha$', fontsize=12)
ax2.set_title(r'Entropy Correction $\alpha(\lambda) = -\frac{1}{2} - \lambda$' + '\nVerified Across Transition', 
              fontsize=14, fontweight='bold')

ax2.set_xlim(-1, 21)
ax2.set_ylim(-1.6, -0.4)
ax2.legend(loc='upper right', fontsize=9)
ax2.grid(True, alpha=0.3)

# Add text box with experiment info
textstr = '\n'.join([
    'Job ID: d5rk768nrckc738vkoo0',
    'Backend: ibm_fez (156 qubits)',
    'Date: January 26, 2026',
    'Model: Kicked Ising (J=0.9, h=0.7)',
    'Shots: 8192 per circuit',
    '',
    'Key finding:',
    '  λ: 0.04 → 0.94 (complete transition)',
    '  α = -1/2 - λ verified at ALL depths'
])
props = dict(boxstyle='round', facecolor='wheat', alpha=0.8)
fig.text(0.5, -0.02, textstr, ha='center', va='top', fontsize=9,
        bbox=props, transform=fig.transFigure)

plt.tight_layout()
plt.subplots_adjust(bottom=0.22)

# Save
plt.savefig('Figure3_Transition.png', dpi=300, bbox_inches='tight')
plt.savefig('Figure3_Transition.pdf', bbox_inches='tight')

print("Figures saved:")
print("  - Figure3_Transition.png")
print("  - Figure3_Transition.pdf")

plt.show()
