#!/usr/bin/env python3
"""
================================================================================
KAELION - EXPERIMENTO DE TRANSICIÓN POR PROFUNDIDAD
================================================================================

Objetivo: Medir λ(depth) en configuración fija.

Motivación:
  - Los experimentos previos muestran que J>0 inmediatamente da λ≈1
  - Pero quizás la transición ocurre con la PROFUNDIDAD del circuito
  - Un circuito shallow podría estar en régimen LQG incluso con J>0
  - A medida que depth aumenta, la información se scrambles y λ→1

Este experimento:
  1. Fija J=0.9, h=0.7 (régimen caótico conocido)
  2. Varía depth desde 0 hasta 20
  3. Mide λ(depth) para ver la transición temporal del scrambling

Predicción teórica:
  - depth=0: λ≈0 (sin evolución, estado inicial preservado)
  - depth→∞: λ→1 (scrambling completo)
  - La transición debería seguir decaimiento exponencial tipo OTOC

Autor: Erick Pérez
ORCID: 0009-0006-3228-4847
Fecha: 26 Enero 2026
================================================================================
"""

import numpy as np
import json
from datetime import datetime

# =============================================================================
# PARÁMETROS
# =============================================================================

N_QUBITS = 4  # Menos qubits para profundidades mayores
SHOTS = 8192

# Profundidades a barrer
DEPTHS = [0, 1, 2, 3, 4, 5, 6, 8, 10, 12, 14, 16, 18, 20]

# Parámetros fijos (régimen caótico)
J_FIXED = 0.9
H_FIXED = 0.7

print("="*70)
print("KAELION - EXPERIMENTO DE TRANSICIÓN POR PROFUNDIDAD")
print("="*70)
print(f"\nParámetros:")
print(f"  N_QUBITS = {N_QUBITS}")
print(f"  SHOTS = {SHOTS}")
print(f"  DEPTHS = {DEPTHS}")
print(f"  J_FIXED = {J_FIXED} (caótico)")
print(f"  H_FIXED = {H_FIXED}")

# =============================================================================
# IMPORTAR QISKIT
# =============================================================================

print("\nImportando Qiskit...")

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2 as Sampler
from scipy.optimize import curve_fit

# =============================================================================
# CONEXIÓN
# =============================================================================

print("\nConectando a IBM Quantum...")
service = QiskitRuntimeService()

try:
    backend = service.backend("ibm_fez")
except:
    backend = service.least_busy(operational=True, simulator=False, min_num_qubits=N_QUBITS)

print(f"Backend: {backend.name}")

pm = generate_preset_pass_manager(backend=backend, optimization_level=3)

# =============================================================================
# CIRCUITOS
# =============================================================================

def create_otoc_circuit(n_qubits, J, h, depth, target=None):
    """Circuito OTOC estándar."""
    if target is None:
        target = n_qubits - 1
    
    qr = QuantumRegister(n_qubits, 'q')
    cr = ClassicalRegister(n_qubits, 'c')
    qc = QuantumCircuit(qr, cr)
    
    # |+⟩
    for i in range(n_qubits):
        qc.h(i)
    
    # V = Z_0
    qc.z(0)
    
    # Forward
    for _ in range(depth):
        for i in range(n_qubits - 1):
            qc.cx(i, i + 1)
            qc.rz(2 * J, i + 1)
            qc.cx(i, i + 1)
        for i in range(n_qubits):
            qc.rx(2 * h, i)
    
    # W = Z_target
    qc.z(target)
    
    # Backward
    for _ in range(depth):
        for i in range(n_qubits):
            qc.rx(-2 * h, i)
        for i in range(n_qubits - 2, -1, -1):
            qc.cx(i, i + 1)
            qc.rz(-2 * J, i + 1)
            qc.cx(i, i + 1)
    
    # V†
    qc.z(0)
    
    # Medir en X
    for i in range(n_qubits):
        qc.h(i)
    
    qc.measure(qr, cr)
    return qc

def extract_lambda(counts, n_qubits):
    """Extrae λ de counts."""
    total = sum(counts.values())
    
    # Entropía
    probs = np.array(list(counts.values())) / total
    probs = probs[probs > 0]
    S = -np.sum(probs * np.log2(probs))
    S_max = n_qubits
    
    lambda_val = S / S_max
    
    # OTOC directo
    all_zeros = '0' * n_qubits
    otoc = counts.get(all_zeros, 0) / total
    
    return lambda_val, otoc

# =============================================================================
# EJECUTAR
# =============================================================================

print(f"\nCreando {len(DEPTHS)} circuitos...")

circuits = []
for d in DEPTHS:
    qc = create_otoc_circuit(N_QUBITS, J_FIXED, H_FIXED, d)
    circuits.append(qc)

print("Transpilando...")
transpiled = pm.run(circuits)

# Mostrar profundidad transpilada
print("\nProfundidad después de transpilar:")
for i, (d, qc) in enumerate(zip(DEPTHS[:5], transpiled[:5])):
    print(f"  depth_logical={d} → depth_physical={qc.depth()}")

print("\nEnviando job...")
sampler = Sampler(backend)
job = sampler.run(transpiled, shots=SHOTS)

print(f"Job ID: {job.job_id()}")
print("Esperando resultados...")

result = job.result()

# =============================================================================
# PROCESAR
# =============================================================================

print("\n" + "="*70)
print("RESULTADOS")
print("="*70)

results = []

print(f"\n{'Depth':>6} | {'λ':>8} | {'OTOC':>8} | {'α(λ)':>8}")
print("-"*40)

for d, pub_result in zip(DEPTHS, result):
    counts = pub_result.data.c.get_counts()
    lambda_val, otoc = extract_lambda(counts, N_QUBITS)
    alpha = -0.5 - lambda_val
    
    results.append({
        'depth': d,
        'lambda': lambda_val,
        'otoc': otoc,
        'alpha': alpha
    })
    
    print(f"{d:>6} | {lambda_val:>8.4f} | {otoc:>8.4f} | {alpha:>8.4f}")

# =============================================================================
# ANÁLISIS: AJUSTAR DECAIMIENTO
# =============================================================================

print("\n" + "="*70)
print("ANÁLISIS: AJUSTE DE DECAIMIENTO")
print("="*70)

depths_arr = np.array([r['depth'] for r in results])
lambdas_arr = np.array([r['lambda'] for r in results])
otocs_arr = np.array([r['otoc'] for r in results])

# Ajustar OTOC ~ A * exp(-λ_L * t) + B
def otoc_decay(t, A, lam_L, B):
    return A * np.exp(-lam_L * t) + B

try:
    # Ajustar
    popt, pcov = curve_fit(
        otoc_decay, 
        depths_arr, 
        otocs_arr, 
        p0=[1, 0.3, 0],
        bounds=([0, 0, -0.5], [2, 5, 0.5]),
        maxfev=5000
    )
    
    A, lam_L, B = popt
    perr = np.sqrt(np.diag(pcov))
    
    print(f"\nAjuste: OTOC(t) = {A:.3f} * exp(-{lam_L:.3f} * t) + {B:.3f}")
    print(f"  A = {A:.3f} ± {perr[0]:.3f}")
    print(f"  λ_L = {lam_L:.3f} ± {perr[1]:.3f}")
    print(f"  B = {B:.3f} ± {perr[2]:.3f}")
    
    # λ_MSS para comparar (límite MSS)
    T_effective = 0.5  # Temperatura efectiva estimada
    lambda_mss = 2 * np.pi * T_effective
    
    print(f"\nComparación con límite MSS:")
    print(f"  λ_L medido = {lam_L:.3f}")
    print(f"  λ_MSS (T=0.5) = {lambda_mss:.3f}")
    print(f"  Ratio λ_L/λ_MSS = {lam_L/lambda_mss:.3f}")
    
    fit_success = True
    
except Exception as e:
    print(f"\nError en ajuste: {e}")
    fit_success = False
    lam_L = None

# =============================================================================
# GUARDAR
# =============================================================================

output = {
    'experiment': 'KAELION_DEPTH_TRANSITION',
    'timestamp': datetime.now().isoformat(),
    'backend': backend.name,
    'job_id': job.job_id(),
    'parameters': {
        'n_qubits': N_QUBITS,
        'shots': SHOTS,
        'J_fixed': J_FIXED,
        'h_fixed': H_FIXED,
        'depths': DEPTHS
    },
    'results': results,
    'fit': {
        'success': fit_success,
        'A': A if fit_success else None,
        'lambda_L': lam_L if fit_success else None,
        'B': B if fit_success else None
    }
}

filename = f"kaelion_depth_transition_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
with open(filename, 'w') as f:
    json.dump(output, f, indent=2)

print(f"\nGuardado: {filename}")

# =============================================================================
# CONCLUSIÓN
# =============================================================================

print("\n" + "="*70)
print("CONCLUSIÓN")
print("="*70)

lambda_0 = results[0]['lambda']
lambda_max = results[-1]['lambda']

print(f"\nλ inicial (depth=0): {lambda_0:.4f}")
print(f"λ final (depth={DEPTHS[-1]}): {lambda_max:.4f}")
print(f"Cambio: Δλ = {lambda_max - lambda_0:.4f}")

if lambda_max - lambda_0 > 0.3:
    print("\n✓ Se observa transición clara con profundidad")
    if fit_success and lam_L:
        print(f"  Tasa de scrambling: λ_L = {lam_L:.3f}")
else:
    print("\n⚠ Transición débil o dominada por ruido")

# Interpretación física
if results[0]['lambda'] < 0.5:
    print("\n  Interpretación: depth=0 está en régimen LQG (λ<0.5)")
else:
    print("\n  Interpretación: Incluso depth=0 muestra λ>0.5 (ruido baseline alto)")

print("\n" + "="*70)
print("✓ EXPERIMENTO COMPLETADO")
print("="*70)
