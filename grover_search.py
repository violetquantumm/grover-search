# Grover's Search — Violet's second Qiskit project
# -------------------------------------------------
# The idea, in plain words:
#   You have 4 boxes. One box hides a prize. A normal search opens
#   boxes one by one — up to 4 tries.
#   Grover's search uses quantum tricks to find the prize in just
#   ONE try (for 4 boxes). That's the whole magic of the algorithm:
#   it makes the right answer louder and the wrong answers quieter.
#
# How it works, in three plain steps:
#   1. Start with 2 qubits in superposition — all 4 answers equally
#      likely (00, 01, 10, 11). Each answer is a box.
#   2. The ORACLE marks the prize box. Here the prize is 11.
#      Marking means: flip the sign of that answer only.
#   3. The DIFFUSER turns up the volume on the marked answer and
#      turns down the others. It's like a mirror that reflects
#      everything around the average.
#   Then measure. The prize box should win almost every time.
#
# The teaching point of this script:
#   Run Grover 0, 1, and 2 times and compare.
#   - 0 rounds: every box 25% — no search happened yet.
#   - 1 round: the prize box wins ~100% — the sweet spot.
#   - 2 rounds: back down to ~25% — you overshot! Grover can be
#     run too many times. More is not always better.
#
# How to run it:
#   python grover_search.py

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

SHOTS = 1000       # how many searches per run
PRIZE = "11"       # the box hiding the prize


def oracle(circuit: QuantumCircuit) -> None:
    """Mark the prize box (11) by flipping its sign.

    A CZ gate flips the sign of |11> only — the other three
    answers (00, 01, 10) are untouched. That sign flip is the mark.
    """
    circuit.cz(0, 1)


def diffuser(circuit: QuantumCircuit) -> None:
    """Turn up the marked answer, turn down the rest.

    H on both qubits, X on both, CZ, X on both, H on both.
    In plain words: flip everything around, mark the average,
    flip back. The marked answer sticks out more each time.
    """
    circuit.h([0, 1])
    circuit.x([0, 1])
    circuit.cz(0, 1)
    circuit.x([0, 1])
    circuit.h([0, 1])


def search(rounds: int) -> dict:
    """Build the circuit, run Grover `rounds` times, return counts."""
    circuit = QuantumCircuit(2, 2)  # 2 qubits = 4 boxes, 2 bits to read out
    circuit.h([0, 1])               # superposition: all 4 boxes equal
    for _ in range(rounds):
        oracle(circuit)
        diffuser(circuit)
    circuit.measure([0, 1], [0, 1])

    simulator = AerSimulator()
    result = simulator.run(circuit, shots=SHOTS).result()
    return result.get_counts(circuit)


def bar(label: str, count: int) -> str:
    """A tiny text bar chart so the result is easy to see."""
    width = int(count / SHOTS * 50)
    star = "  <-- prize" if label == PRIZE else ""
    return f"  {label:<4} {count:>4}  {'#' * width}{star}"


def show(title: str, counts: dict) -> None:
    print(f"\n{title}")
    for box in ["00", "01", "10", "11"]:
        print(bar(box, counts.get(box, 0)))
    prize_share = counts.get(PRIZE, 0) / SHOTS
    print(f"  prize box {PRIZE} found: {prize_share:.1%} of the time")


if __name__ == "__main__":
    print(f"Grover's search — 4 boxes, prize in box {PRIZE}, "
          f"{SHOTS} searches each")
    show("1) 0 rounds (no search — every box equally likely):",
         search(rounds=0))
    show("2) 1 round (the sweet spot — prize wins):",
         search(rounds=1))
    show("3) 2 rounds (overshot — the prize fades again):",
         search(rounds=2))
    print("\nTakeaway: one Grover round finds the prize in 4 boxes. "
          "Zero rounds is guessing, two rounds overshoots — "
          "quantum search has a perfect number of steps, and more "
          "isn't better.")
