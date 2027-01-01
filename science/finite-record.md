# How many classical records support a quantum memory?

Keep the [fair Haar half-space test](model.md), scoring forced guesses by twice success probability minus one. Limit the classical record that survives until disclosure to L symbols. All memory in a symbol has dimension at most m. Fresh private randomness is allowed, but a remembered outcome or seed counts. For even d ≥ 2, 1 ≤ m ≤ d and every positive integer L, optimal average bias is

```math
\Theta\left(\min\left\{\sqrt{m/d},m\sqrt L/d\right\}\right)
```

unless m = L = 1, in which case it is zero. This prices the record in the discrimination model of [post-measurement information](https://arxiv.org/abs/quant-ph/0608014). The [two-plane recovery task](record-size.md) has a different input and score.

## An upper bound without revealing a Kraus label

Let A = 2P−I and write Φⱼ for the completely positive branch maps, together trace preserving. The Helstrom bias is the mean of the sum of the trace norms of Φⱼ(A), divided by d. Haar conjugation gives, for every matrix B,

```math
\mathbb E|\mathrm{Tr}(BA)|^2=
\frac d{d^2-1}\left(\mathrm{Tr}(B^\dagger B)-|\mathrm{Tr}B|^2/d\right).
```

Indeed the two-copy average of A tensor A is a combination of identity and swap by unitary invariance. Its trace is zero and its trace against swap is d, fixing the coefficients.

Summing over output matrix units gives expected squared Hilbert–Schmidt norm at most d/(d²−1) times the squared Hilbert–Schmidt norm of the unnormalized Choi matrix, since reshuffling preserves entry squares. Each Choi matrix has norm at most m. In fact its partial trace over output is bounded by identity and pinching in the output basis costs a factor at most m for a positive matrix, by Cauchy–Schwarz. Choi traces sum to d. Thus the sum of expected squared output norms is O(m). Converting to trace norm costs √m and adding branches costs √L, giving the second bound. With free classical records the [flat instrument](model.md) reads the restriction of A to an m-plane, normalized by m. Applying the same second moment to its m² entries and Cauchy–Schwarz gives the first bound.

## Discard part of the input coherently

Use l = min(L, floor(d/m)) blocks of dimension mr where r = floor(d/(ml)). Read the block label, identify the block with dimensions m times r and trace out the r factor. Send leftover input dimensions to the maximally mixed state with the first label. This fits the record cap.

For m ≥ 2 ignore the trace part on each label. Write W for the partial trace of the compressed A and W₀ for its traceless part. The discarded trace part can cost at most a factor two, since projection onto traceless matrices has trace-norm operator norm at most two. The extra maximally mixed term disappears. Testing W against an orthonormal traceless basis and using the moment identity gives

```math
\mathbb E\|W_0\|_2^2=(m^2-1)rd/(d^2-1).
```

For each unit vector u, its quadratic form on W₀ is Tr(BA) where B is the traceless part of its projector tensored with the r-dimensional identity inside the block and extended by zero. This centered functional of the Haar unitary is 2√r-Lipschitz in Hilbert–Schmidt distance, by expanding the difference of conjugations. [Meckes and Meckes, Corollary 17](https://arxiv.org/pdf/1210.2681#page=13) and a one-quarter net of at most 9 to power 2m vectors give

```math
\Pr(\|W_0\|_\infty>t)\le 2\cdot 9^{2m}\exp(-c d t^2/r).
```

Here the net controls the norm within a factor two. On the event above t = C√(mr/d), the expected contribution to the squared Hilbert–Schmidt norm is at most half its total for C sufficiently large, by integrating the tail times m using ‖W₀‖₂² ≤ m‖W₀‖∞². Below t divide the squared Hilbert–Schmidt norm by t to lower bound the trace norm. This gives order at least m√(mr/d) per label, as required since lmr ≥ d/2.

For m = 1 and l ≥ 2 use all labels except the first. Each is a rank-r projection with r ≤ d/2. Its scalar second moment is at least r/(2d) and its absolute tail is at most twice exp(−cdt²/r) by the same concentration. Truncating at C√(r/d) gives expected absolute value at least a constant times √(r/d). This finishes all nontrivial cases. The result uses a Haar average. A finite record need not equalize all disclosed planes.

## Check the example

Run `python3 verification/check_finite_record.py` from the repository root with NumPy. The test computes the Haar second-moment identity from a finite orthonormal matrix basis and checks it against sampled projectors. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.

[Overview](../README.md) · [Worked example](../learning/README.md#finite-record) · [Code](../verification/check_finite_record.py)
