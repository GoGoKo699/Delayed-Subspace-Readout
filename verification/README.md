# Finite checks

At the root, use Python 3.11 or later with assertions enabled. Install NumPy in a virtual environment using the pinned [requirements](requirements.txt). The calculations use complex double precision.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

Expected output

```text
Coordinate completeness, ranks and guessing scores verified.
Spectral mass and bias quadrature verified.
```

The finite tests build planes from a fixed Gaussian seed and use an independent singular-value expression for the guessing probability. The endpoint threshold is 10⁻¹⁰. Midpoint quadrature after a trigonometric substitution checks the continuous density plus atoms at fractions 1/4, 1/2 and 3/4. These checks cannot establish instrument optimality or random matrix convergence.

[Script](check.py) · [Analytical argument](../science/README.md)

## How many classical records?

Run `python3 verification/check_records.py` from the root. The [two-block example](check_records.py) evaluates both scores from singular values. The printed derivative jumps are 1 for Bell fidelity and −2 for exact success, within 10⁻⁸ at step 10⁻⁵. This illustrates the [one-sided argument](../science/record-size.md) on a particular complete instrument.

## How many classical records support a quantum memory?

[Proof](../science/finite-record.md)

Run `python3 verification/check_finite_record.py` from the repository root with NumPy. The test computes the Haar second-moment identity from a finite orthonormal matrix basis and checks it against sampled projectors. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.

## What does forbidding the classical record cost?

From the project root run `python3 verification/check_one_record.py` with assertions enabled. Expect `OK` on the final line. The [derivation](../science/one-record.md) explains the finite example and its limits.
