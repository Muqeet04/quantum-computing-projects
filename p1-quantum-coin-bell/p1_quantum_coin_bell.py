"""
Project 1: Quantum Coin & Entangled Pair ("Hello, quantum world")
=================================================================

Runs entirely on your laptop with a simulator. No IBM account needed.

Setup (once):
    python -m venv qenv
    # Windows: qenv\\Scripts\\activate     macOS/Linux: source qenv/bin/activate
    pip install "qiskit[visualization]"
Run:
    python p1_quantum_coin_bell.py

What it does:
    1. Quantum coin     - 1 qubit, Hadamard gate -> superposition -> ~50/50 counts
    2. Interference     - H then H again -> back to 0 every time
    3. Bell pair        - H + CNOT -> entanglement -> only '00' and '11'
    4. Stretch: GHZ     - 3 entangled qubits -> only '000' and '111'
    5. Stretch: biased coin - RY(theta) rotation -> P(1) = sin^2(theta/2)
Each experiment prints its counts and a PASS/FAIL check, and the histograms
are saved as PNG files next to this script.

Terms:
    qubit        quantum bit; its state is a vector of 2 "amplitudes" [a, b]
    measurement  reading a qubit out as 0 or 1; P(0)=|a|^2, P(1)=|b|^2
    shot         one run of the circuit + one measurement
    counts       how many shots gave each result (a histogram)
    bit order    Qiskit writes qubit 0 as the RIGHTMOST character of '01'
"""

import math

import numpy as np
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler
from qiskit.quantum_info import Statevector

SHOTS = 1000
sampler = StatevectorSampler()   # ideal (noise-free) simulator built into Qiskit 2.x


def run(circuit, shots=SHOTS):
    """Run a circuit on the simulator and return its counts dictionary."""
    result = sampler.run([circuit], shots=shots).result()
    return result[0].data.meas.get_counts()   # 'meas' is created by measure_all()


def check(name, ok, detail):
    print(f"   [{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    return ok


def save_histogram(counts, title, filename):
    """Save a histogram PNG (skipped quietly if matplotlib is missing)."""
    try:
        import matplotlib
        matplotlib.use("Agg")
        from qiskit.visualization import plot_histogram
        fig = plot_histogram(counts, title=title)
        fig.savefig(filename, bbox_inches="tight")
        print(f"   histogram saved -> {filename}")
    except Exception as e:  # noqa: BLE001
        print(f"   (histogram not saved: {e})")


results = []

# ---------------------------------------------------------------- 1. coin
print("\n1) QUANTUM COIN  - H puts |0> into superposition [1/sqrt2, 1/sqrt2]")
coin = QuantumCircuit(1)
coin.h(0)
print("   amplitudes before measuring:", np.round(Statevector(coin).data, 3))
coin.measure_all()
print(coin.draw())
c = run(coin)
print("   counts:", c)
ones = c.get("1", 0)
# A fair 1000-shot coin lands within ~3 standard deviations (±~47) of 500
results.append(check("coin is ~50/50", abs(ones - SHOTS / 2) < 3 * math.sqrt(SHOTS) / 2,
                     f"{ones}/{SHOTS} ones"))
save_histogram(c, "Quantum coin (H gate)", "p1_coin.png")

# ------------------------------------------------------- 2. interference
print("\n2) INTERFERENCE  - H then H: the two paths to '1' cancel out")
hh = QuantumCircuit(1)
hh.h(0)
hh.h(0)
hh.measure_all()
c = run(hh)
print("   counts:", c)
results.append(check("H-H always gives 0", c == {"0": SHOTS}, str(c)))

# ------------------------------------------------------------ 3. Bell pair
print("\n3) BELL PAIR  - H on q0, then CNOT(q0 -> q1) entangles the qubits")
bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)          # flip q1 if q0 is 1
print("   amplitudes for 00,01,10,11:", np.round(Statevector(bell).data, 3))
bell.measure_all()
print(bell.draw())
c = run(bell)
print("   counts:", c)
only_matching = set(c) <= {"00", "11"}
balanced = abs(c.get("00", 0) - SHOTS / 2) < 3 * math.sqrt(SHOTS) / 2
results.append(check("only '00' and '11' appear", only_matching, str(sorted(c))))
results.append(check("'00' and '11' roughly equal", balanced, f"00={c.get('00', 0)}, 11={c.get('11', 0)}"))
save_histogram(c, "Bell state (H + CNOT)", "p1_bell.png")

# ------------------------------------------------------ 4. stretch: GHZ
print("\n4) STRETCH: GHZ  - 3 entangled qubits (prediction: only 000 and 111)")
ghz = QuantumCircuit(3)
ghz.h(0)
ghz.cx(0, 1)
ghz.cx(1, 2)
ghz.measure_all()
c = run(ghz)
print("   counts:", c)
results.append(check("only '000' and '111' appear", set(c) <= {"000", "111"}, str(sorted(c))))
save_histogram(c, "GHZ state (3 qubits)", "p1_ghz.png")

# ------------------------------------------------- 5. stretch: biased coin
print("\n5) STRETCH: BIASED COIN  - RY(theta) gives P(1) = sin^2(theta/2)")
print(f"   {'theta':>7} {'predicted':>10} {'measured':>9}")
shots = 4000
all_close = True
for theta in [0, math.pi / 4, math.pi / 2, 2 * math.pi / 3, math.pi]:
    qc = QuantumCircuit(1)
    qc.ry(theta, 0)
    qc.measure_all()
    measured = run(qc, shots).get("1", 0) / shots
    predicted = math.sin(theta / 2) ** 2
    all_close &= abs(measured - predicted) < 0.04
    print(f"   {theta:7.3f} {predicted:10.3f} {measured:9.3f}")
results.append(check("measured P(1) matches sin^2(theta/2)", all_close, "within 0.04"))

# ---------------------------------------------------------------- summary
print(f"\n{sum(results)}/{len(results)} checks passed.")
print("Run it again: the counts change slightly each time. That's quantum randomness, not a bug.")
