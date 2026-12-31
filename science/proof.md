# The guessing and rejection laws

## Read a posterior probability

The input averaged over the fair bit is I/d for every orientation. Therefore the joint prior of the disclosed plane P and instrument plane Q is product Haar in the continuous construction. Within Q the two unnormalized alternatives after conditioning on both planes are

```math
\frac{QPQ}{m},\qquad \frac{Q-QPQ}{m}.
```

They commute. Measuring their common eigenbasis yields a uniformly sampled index among the m eigenvalues x of QPQ on Q. The posterior probability of the first bit is x. All decision rules reduce to a classical choice on that number. In particular a penalty for errors gives a rejection interval by comparing the three conditional expected rewards.

A conclusive error-free answer requires x=0 or 1. For independently oriented planes the nullspace of QPQ within Q has dimension max(0,m−h) almost surely, and so does the corresponding eigenspace at one. Indeed the overlaps with a fixed h-plane have maximal possible rank, since an appropriate minor of a Gaussian frame generating Q is a nonzero polynomial. Apply the same argument to the complementary plane. Consequently

```math
P_{\rm exact}=\frac{2\max(0,m-h)}{m}.
```

When forced to guess, choose the more likely bit. For fixed Q and Haar P this gives

```math
P_{\rm guess}=\frac12+\frac1m\,\mathbb E\sum_j |x_j-1/2|.
```

Even a one-dimensional projection usually has unequal overlaps with the two half spaces. A purely classical memory therefore beats a random guess.

## Large dimensions

Suppose m/d tends to g strictly between zero and one. Put a=2√(g(1−g)) and b=|1−2g|. Write v=2x−1. The limiting probability density on the interior of the continuous band is

```math
\frac{\sqrt{a^2-v^2}}{2\pi g(1-v^2)},\qquad |v|\lt a.
```

There are also atoms of mass max(0,g−1/2)/g at **each** endpoint −1 and 1. This is the [random projection law](../references/README.md) with one rank fraction 1/2, restricted to Q. In the full ambient normalization the upper and lower continuous endpoints for x are 1/2 ± √(g(1−g)). Remove the zero eigenvalues outside Q, divide the remaining measure by g and change variables. This normalization matters above half. Equivalently the interior eigenvalues for g above half follow from those on the complementary plane by pairing x with 1−x in each nontrivial two-dimensional projection block.

The guessing score is bounded and continuous in x, so weak convergence suffices for the limit. The limiting bias 2P_guess−1 equals

```math
\frac{a-b\arctan(a/b)}{\pi g}+\frac{\max(0,2g-1)}{g}.
```

At b=0 use the continuous value of the product. To integrate the continuous part, use u=√(a²−v²) on the positive band. The integral after removing 1/(πg) becomes the integral of u²/(b²+u²) from 0 to a. At g=1/2 the bias is 2/π. The error-free score cannot be deduced just by integrating a discontinuous endpoint indicator against a weak limit. The finite rank count above settles it directly.

[The optimal instrument](model.md) · [Reproduction](../verification/README.md) · [Sources](../references/README.md)
