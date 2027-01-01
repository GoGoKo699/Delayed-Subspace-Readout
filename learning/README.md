# Learning route

[Scientific guide](../science/README.md) · [Examples to reproduce](../verification/README.md)

## Reading bridge

Use [John Watrous, The Theory of Quantum Information, 2018 pre-publication edition](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf).

- **2.2.2** — Use a Kraus representation to describe a storage operation, retaining the classical branch.
- **3.1.1, Theorem 3.4** — Compare the trace norm formula for two states with the posterior choice after diagonalization.

Imagine a drawer of possible measurement axes. The axis is chosen before storage but named afterwards. Watrous treats a known binary experiment. Here the same early instrument must work for every orientation. Pull the late decision back through a Kraus operator and optimize a split of its effect. Rotational averaging makes every retained singular direction equally useful. Only then can the binary decision be treated as a textbook problem.

To move from a bit to a returned qubit, use Watrous §§2.2.2 and 3.2.1. Refine each classical outcome into Kraus branches and square the fidelity against a pure Bell pair. Compare the mean score with the score on a plane passing through the kernel of one branch.

## Background and preliminaries

The first 12 milestones build the language of the experiment. The remaining 18 follow its argument through the operational conclusion. Each step builds on the preceding one unless earlier steps are listed separately.

### M01 · What is the hidden bit?

The source populates one of two orthogonal half-dimensional spaces with equal prior probability.

Starting point · [2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [The optimal instrument](../science/model.md)

### M02 · Why use a mixed state?

Uniformity inside each space removes information about a preferred vector and leaves a projector as the label.

Builds on M01 · [2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [The optimal instrument](../science/model.md)

### M03 · What would early disclosure allow?

With the projector in hand the two possibilities are perfectly distinguishable. The timing creates the difficulty.

Builds on M02 · [2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [The optimal instrument](../science/model.md)

### M04 · What counts as quantum memory?

Each classical branch may retain at most m coherent levels. There is no bound on the number of branches.

Builds on M03 · [2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [The optimal instrument](../science/model.md)

### M05 · How is a branch represented?

Its linear map sends the original vector into the memory and can decrease its norm.

Builds on M04 · [2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [The optimal instrument](../science/model.md)

### M06 · Why expose the Kraus index?

A finer record allows all original decisions and possibly more, so bounding refined strategies suffices.

Builds on M05 · [2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [The optimal instrument](../science/model.md)

### M07 · How is probability charged?

The branch effect is the product of its adjoint and itself. Summing effects gives identity.

Builds on M05, M06 · [3.1.1, Theorem 3.4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [The optimal instrument](../science/model.md)

### M08 · What is a late decision?

A POVM partitions probability into guesses and rejection after the orientation becomes known.

Builds on M07 · [3.1.1, Theorem 3.4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [The optimal instrument](../science/model.md)

### M09 · Which score includes rejection?

A payoff table can reward or penalize a decision separately under each possible bit.

Builds on M08 · [3.1.1, Theorem 3.4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [The optimal instrument](../science/model.md)

### M10 · How do conditional and total scores differ?

Weight every branch by its probability before optimizing. An individually accurate rare branch may add little.

Builds on M07, M09 · [3.1.1, Theorem 3.4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [The optimal instrument](../science/model.md)

### M11 · What does binary discrimination optimize?

The positive part of the weighted state difference selects the best guess when guesses are mandatory.

Builds on M10 · [3.1.1, Theorem 3.4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [The optimal instrument](../science/model.md)

### M12 · Where is the real optimization?

Combine the memory cap with late decision freedom. Only the instrument must be fixed before the projector arrives.

Builds on M03, M04, M10, M11 · [3.1.1, Theorem 3.4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [The optimal instrument](../science/model.md)

## Narrative and innovation

### M13 · How does one pull a decision back?

Sandwich each late effect by the branch operator and its adjoint. The pieces sum to the branch effect.

Builds on M12 · [The optimal instrument](../science/model.md)

### M14 · Is every such split feasible?

Invert the positive square root on its support and transport the pieces through the polar isometry.

Builds on M13 · [The optimal instrument](../science/model.md)

### M15 · Why is the best score concave?

Mix feasible splits to produce a split for the mixed branch effect, preserving the weighted payoff.

Builds on M14 · [The optimal instrument](../science/model.md)

### M16 · Why is the score homogeneous?

Rescaling all the pieces scales all branch probabilities by the same number.

Builds on M10, M13 · [The optimal instrument](../science/model.md)

### M17 · What does the Haar prior remove?

Conjugating the branch effect can be undone by a change of orientation in the average.

Builds on M16 · [The optimal instrument](../science/model.md)

### M18 · Why flatten the spectrum?

Average rotations inside a containing m-plane. Concavity bounds the original score by that of the flat effect.

Builds on M15, M17 · [The optimal instrument](../science/model.md)

### M19 · How does the rank cap become a total bound?

Sum the flat-effect bounds using homogeneity and the total trace d across branches.

Builds on M16, M18 · [The optimal instrument](../science/model.md)

### M20 · Can a discrete instrument attain the average?

Summing equally weighted coordinate projections counts each coordinate equally often and realizes the bound.

Builds on M19 · [The optimal instrument](../science/model.md)

### M21 · Why does one encoder serve multiple objectives?

Each payoff exposes an attainable boundary with the same compression. Randomized readouts fill the convex decision region.

Builds on M09, M19, M20 · [The optimal instrument](../science/model.md)

### M22 · How are the two alternatives related after storage?

They are complements on the retained plane up to a common normalization, so they commute.

Builds on M21 · [The guessing and rejection laws](../science/proof.md)

### M23 · What does an eigenvalue mean?

With the label averaged out, memory is maximally mixed on the chosen plane. Each eigenvalue is a posterior bit probability.

Builds on M22 · [The guessing and rejection laws](../science/proof.md)

### M24 · When is an answer certain?

Only zero or one posterior permits a conclusive error-free answer. Count nullspaces of both compressed states.

Builds on M23 · [The guessing and rejection laws](../science/proof.md)

### M25 · Where does the half-dimension threshold come from?

A generic overlap with an h-plane has maximal rank. Additional dimensions force exact intersections.

Builds on M22, M24 · [The guessing and rejection laws](../science/proof.md)

### M26 · Why can a classical record still help?

The scalar overlap fluctuates around half. Guessing its more likely sign beats chance without permitting certainty.

Builds on M25 · [The guessing and rejection laws](../science/proof.md)

### M27 · What controls proportional storage?

Pass from individual eigenvalues to the global distribution of a compressed random projection.

Builds on M26 · [The guessing and rejection laws](../science/proof.md)

### M28 · How should atoms be counted?

Remove the ambient zero directions outside memory and normalize by m. Above half, each endpoint has mass.

Builds on M25, M27 · [The guessing and rejection laws](../science/proof.md)

### M29 · What happens exactly at half?

Integrate the absolute posterior bias against the continuous law. It stays positive while both endpoint masses vanish.

Builds on M28 · [The guessing and rejection laws](../science/proof.md)

### M30 · What does the distinction buy?

Use the same physical compression for every error penalty, but read the spectral tails for a cautious decision and the whole spectrum for forced guesses.

Builds on M21, M25, M29 · [The guessing and rejection laws](../science/proof.md)

Extend M30 to quantum return. Vary the angle of one disclosed direction through a branch kernel and compare the two one-sided slopes. Use the [record-size theorem](../science/record-size.md) to explain why discretizing a complete instrument preserves normalization.

<a name="finite-record"></a>

## How many classical records support a quantum memory?

A receiver can keep eight quantum levels for an input of dimension 512. On the scale of powers of two, how many distinct labels restore the unlimited-record guessing law?

**Solution.** The two estimates cross at L = 512/8 = 64. At that value partition the input into 64 orthogonal eight-dimensional blocks and retain the block index. Halving the number of classical bits gives eight labels and loses a factor of order the square root of eight in bias.

[Full argument](../science/finite-record.md) · [Check the calculation](../verification/check_finite_record.py)

## What does forbidding the classical record cost?

Count dimensions after projecting an unknown half-space through the memory map. An outcome with conclusive support must be orthogonal to the entire wrong image. Track the extra level needed when the operation cannot leave a classical label.

[Follow the argument](../science/one-record.md) · [Check the example](../verification/check_one_record.py)
