# Reading a subspace label after the basis arrives

How much quantum memory does a receiver need when the choice of basis arrives late? A source encodes a fair bit in the maximally mixed state of one of two complementary half-dimensional subspaces. The orientation is uniform. The receiver stores one specimen before learning the orientation.

A single compression scheme is optimal for every reward for a right answer, a wrong answer and a rejection. Measure a randomly oriented rank-m subspace with a classical record of the outcome, retaining the projected system. Then diagonalize the disclosed projector inside the memory.

| Memory dimension m in input dimension d | Best probability of a conclusive, error-free answer |
| --- | --- |
| At most d/2 | 0 |
| Above d/2 | 2−d/m |
| d | 1 |

Guessing always gives a positive advantage, even with purely classical storage. At half dimension the optimal guessing probability tends to 1/2 + 1/π as d grows, while any error-free reader must still reject every trial.

[The optimal instrument](science/model.md) · [The guessing and rejection laws](science/proof.md) · [Scientific guide](science/README.md) · [30 learning milestones](learning/README.md) · [Sources](references/README.md)

Run `python3 verification/check.py` at the repository root. See the [finite checks](verification/README.md) for requirements and expected output.

## How many classical records?

For a different task, [Late Support Quantum Compression](https://github.com/GoGoKo699/Late-Support-Quantum-Compression) supplies the decoder scores for returning a qubit on a later-disclosed complex two-plane. Our projection instrument attains both worst-plane optima. In four dimensions with two memory levels, exact success **2/5** and deterministic Bell fidelity **303/350** can each be approached with finite records but neither can be attained even with countably many labels.

[Joint calculation](science/record-size.md) · [Finite test](verification/check_records.py)

## How many classical records support a quantum memory?

For a Haar half-space bit with m quantum levels and L classical records, the optimal guessing bias has order min(√(m/d), m√L/d) except for the trivial one-state memory.

[Derivation and scope](science/finite-record.md) · [Worked example](learning/README.md#finite-record) · [Finite check](verification/check_finite_record.py)

## What does forbidding the classical record cost?

With no stored classical label and m smaller than d, optimal error-free Haar half-space acceptance is 2 max(0,m−1−d/2)/d, with a sharp penalty of one memory level before any success.

[Derivation](science/one-record.md) · [Worked connection](learning/README.md) · [Finite check](verification/check_one_record.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
