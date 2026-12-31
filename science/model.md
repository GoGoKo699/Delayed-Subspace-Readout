# The optimal instrument

## Task and decision scores

Let d be even and h=d/2. Draw a rank-h projector P uniformly under unitary conjugation on complex d-space. With equal prior probabilities send P/h or (I−P)/h. Before P is disclosed the receiver applies any instrument, keeping unlimited classical data and at most m coherent dimensions on every branch, where 1 ≤ m ≤ d. Afterwards the receiver knows P exactly and outputs a guess or rejects. There is no further access to the input.

We optimize the mean of any fixed real payoff table indexed by bit and decision. A linear score covers guessing directly. Hard constraints on average error can also be treated since we will reproduce the entire attainable set of conditional decision frequencies averaged over P.

## Why a flat compression suffices

Refine each classical branch into single Kraus operators A. Refinement can only help and does not increase the quantum dimension. Write B=A†A. The later readout pulls back to positive operators F for the decisions, summing to B. Conversely every such split is possible. Conjugate the pieces by the inverse square root on the support of B and use the polar isometry of A to transport this POVM to the memory. Complete it arbitrarily outside the range.

At fixed P the best branch payoff is the maximum of a linear function of the split. It is homogeneous and concave in B because mixing feasible splits gives a feasible split of the mixture. Here the payoff already includes branch probabilities. Dividing by the probability of a branch would invalidate this argument. Average over P. The resulting function f is invariant under conjugating B.

Embed its support in any m-plane with projector Q. Averaging rotations within that plane replaces B by Q times tr(B)/m. Concavity therefore gives

```math
f(B)\leq\frac{\mathrm{tr} B}{m} f(Q).
```

The branch traces sum to d, including integration for continuous classical records. In the latter case one may take the trace of the instrument's positive Choi measure as a dominating finite measure and refine its matrix density. Thus the total score is at most d f(Q)/m.

## A common encoder

Choose a Haar m-plane with base measure μ in the following **instrument**, retaining the classical plane and the m coordinates of the projected vector. Its effect density is

```math
B_Q=\frac{d}{m} Q,\qquad \int B_Q\,d\mu(Q)=I.
```

Operationally this is a generalized measurement. For average performance one can instead take all coordinate m-subsets with equal base weights. Their projectors have the same mean and every rank-m projector has the same f. The Haar version also equalizes performance over every disclosed orientation by covariance. The model allows a continuous classical record. The discrete construction attains the same averages using a finite record.

Both reach the bound for every payoff, changing only the decoder. The decision tables of the finite encoder with arbitrary late POVMs are convex and compact. For example the measurable bounded effects form a weak-star compact set, since positivity and summing to identity are closed under integration against all positive test functions, and average scores are continuous linear functionals. Separation by linear scores now shows that no other encoder enlarges this set. Equivalently, one can implement every reward-exposed point and randomize at ties.

Next · [The guessing and rejection laws](proof.md) · [Sources](../references/README.md)
