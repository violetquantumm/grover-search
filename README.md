# Grover's Search — Violet's second Qiskit project

**The idea in one sentence:** 4 boxes, one hides a prize — Grover's search
finds it in one try instead of checking boxes one by one.

## How to run it

```bash
python grover_search.py
```

No install needed — it uses the same virtualenv as the coin flip
(Qiskit 2.6.2 + qiskit-aer).

## What it does

Three runs, 1,000 searches each, prize hidden in box `11`:

| Rounds | Prize found | What it means |
|--------|-------------|---------------|
| 0 | ~25% | No search yet — pure guessing |
| 1 | ~100% | **The sweet spot** — prize wins every time |
| 2 | ~25% | Overshot — the prize fades back to guessing |

## The two new ideas

- **Oracle** — a CZ gate that marks the prize box by flipping its sign.
  Only `11` gets marked; the other boxes are untouched.
- **Diffuser** — turns up the marked answer and turns down the rest.
  H, X, CZ, X, H. It reflects everything around the average, so the
  marked answer sticks out more.

## The lesson worth remembering

Grover's search has a *perfect* number of steps. More is not better —
run it twice and you're back to guessing. That "overshoot" idea shows
up all over quantum algorithms.

## Try next

- Change `PRIZE = "11"` to another box (but the oracle as written only
  marks `11` — changing the prize means changing the oracle too; good
  puzzle: how would you mark `01` instead? Hint: flip a qubit with X
  before and after the CZ).
- Grow to 3 qubits (8 boxes) and find how many rounds are the sweet
  spot there. Spoiler from the math: 2 rounds.
