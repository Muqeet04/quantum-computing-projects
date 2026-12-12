# Quantum Computing Projects

Hands-on projects from my path learning quantum computing from scratch with **Qiskit 2.x**.
Every project runs on a local simulator. Real IBM quantum hardware is optional.

| # | Project | Concepts | Status |
|---|---------|----------|--------|
| 1 | [Quantum Coin & Entangled Pair](p1-quantum-coin-bell/) | qubits, superposition, measurement, interference, entanglement | ✅ Done |
| 2 | Interference, Phase & Noise | phase, transpilation, noise models | ⏳ Planned |
| 3 | BB84 Quantum Key Distribution | measurement bases, eavesdropper detection | ⏳ Planned |
| 4 | Grover's Search + why PQC matters | oracles, amplitude amplification | ⏳ Planned |
| 5 | Variational Quantum Classifier | hybrid quantum-classical ML (PennyLane) | ⏳ Planned |

## Setup

```bash
python -m venv qenv
# Windows: qenv\Scripts\activate      macOS/Linux: source qenv/bin/activate
pip install -r requirements.txt
```

## Project 1: Quantum Coin & Entangled Pair

```bash
python p1-quantum-coin-bell/p1_quantum_coin_bell.py
```

| Experiment | Circuit | Expected | Got (1,000 shots) |
|---|---|---|---|
| Quantum coin | H | ~50/50 | `{'0': 501, '1': 499}` |
| Interference | H, H | always `0` | `{'0': 1000}` |
| Bell pair | H, CNOT | only `00` / `11` | `{'00': 530, '11': 470}` |
| GHZ (3 qubits) | H, CNOT, CNOT | only `000` / `111` | `{'000': 472, '111': 528}` |
| Biased coin | RY(θ) | P(1) = sin²(θ/2) | matches within 0.04 |

The script checks each result automatically. Counts change slightly every run because measurement is random.

![Bell state histogram](p1-quantum-coin-bell/p1_bell.png)
