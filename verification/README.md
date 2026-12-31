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
