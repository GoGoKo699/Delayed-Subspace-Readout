# When a finite record only approaches the optimum

The [binary experiment](model.md) permits a finite record for its optimal Haar average. What if the receiver must **return a qubit on every possible two-plane**? The distinction between an average and a guarantee now matters.

## A storage experiment

One specimen occupies an arbitrary complex two-plane in d dimensions. The plane is fixed independently of the instrument and named only after compression to at most m quantum levels and a classical record. Require either exact heralded return on the whole plane or deterministic return scored by squared Bell overlap with an untouched reference. Take the worst plane. Include all randomness shared across storage in the record, apart from the later disclosure itself.

For 2 ≤ m below d, **no countable record attains the optimal Bell score**. For 2 ≤ m ≤ d−2 the same holds for exact success. Finite records approach both simultaneously.

To see the target, refine each branch to one Kraus operator A. This preserves countability and cannot hurt either guarantee. Write V for an orthonormal pair spanning the plane and G = V†A†AV. The [two decoder calculations](https://github.com/GoGoKo699/Late-Support-Quantum-Compression/blob/cda7e40e615a5d018a93733a8c9cffb01ca4bc14/science/model.md) give unconditional branch scores

```math
\lambda_{\min}(G),\qquad
\frac{\operatorname{tr}G+2\sqrt{\det G}}{4}.
```

Both are concave and homogeneous in the effect. The [support averaging argument](model.md) therefore bounds each Haar average by the score of the uniform rank-m projection instrument with effect density (d/m)Q. This instrument attains the same value for every plane by covariance. The [joint calculation](https://github.com/GoGoKo699/Late-Support-Quantum-Compression/blob/main/science/arbitrary-planes.md) gives 2/5 and 303/350 at d=4, m=2.

Thus an encoder reaching a worst-plane optimum must have **constant** optimized score. Indeed the average is at most that optimum, Haar measure has full support, and both sums are continuous. Each branch is bounded by its squared operator norm, whose sum is at most d by completeness.

## A corner in the Bell score

The trace terms sum to 1/2. For V with columns v and u, the remaining contribution of A is half the area of the parallelogram in the complex exterior power, namely the norm of Av ∧ Au divided by two. This follows from the Gram determinant. A branch of rank at least two must exist, since the Haar instrument has positive area almost surely.

Choose such a branch. Take orthogonal right singular vectors v,w for positive singular values a,b, and a unit vector u in its kernel. Keep v and replace u by

```math
u(t)=u\cos t+w\sin t.
```

The area contribution is ab |sin t|/2. Its right derivative minus its left derivative at zero equals ab. Every other branch contributes a norm of a smooth vector times a positive constant. Away from a zero of that vector the derivative jump is zero. At a zero it is nonnegative. Difference quotients near zero are bounded by the squared operator norm of each branch, so dominated convergence permits summing the one-sided derivatives. Their positive jump contradicts constancy.

## A corner in exact success

For m ≤ d−2 a rank-two or higher branch has at least two orthogonal kernel directions. Some such branch is necessary since two projected columns are independent almost surely under the Haar instrument.

Choose two orthogonal positive right singular directions and mix each with a different orthonormal kernel direction. If their singular values are a,b, the resulting Gram matrix is diagonal with entries a² cos² s and b² cos² t. Choose interior angles so both entries equal the same positive number below min(a²,b²). Varying just s gives the lesser entry a strictly negative derivative jump at equality.

For every other branch the least eigenvalue is a minimum of smooth unit-vector quadratic forms. Its right derivative is the smallest derivative on the minimizing eigenspace and its left derivative the largest. This follows by testing a fixed minimizer in one direction and taking converging subsequences of nearby minimizers for the reverse bound. Thus no jump can cancel the first. The difference quotients are bounded by twice the squared operator norm, so the countable sum again contradicts constancy.

The dimension condition is sharp. At m=d−1, take effects projecting off one coordinate each, scaled by 1/(d−1). For coordinate j the unscaled least eigenvalue is one minus the squared norm of row j of V. Those row norms squared sum to two, yielding constant success (d−2)/(d−1). The effects are flat, so their average attains the bound.

## Finite approximation

Use all coordinate m-subsets with equal weights and scale their projectors by d/m. Their mean effect is exactly identity. Rotate the complete instrument by a common unitary and record the rotation and subset. Haar rotation gives the continuous optimum. Partition the compact unitary group into finitely many small cells, use a representative of each with its cell probability, and keep every subset. Each instrument remains complete. Joint uniform continuity in rotation and input plane gives uniform approximation of both scores. The smaller singular value filter remains exact whenever it accepts.

[Check the corners](../verification/check_records.py) · [Scientific guide](README.md) · [Overview](../README.md)
