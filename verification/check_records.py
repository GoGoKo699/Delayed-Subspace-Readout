"""Test both derivative jumps on a complete two-outcome instrument."""
import numpy as np

v, w, u, z = np.eye(4)
blocks = np.array([[v, w], [u, z]])
assert np.array_equal(sum(a.T @ a for a in blocks), np.eye(4))


def scores(first, second):
    frame = np.stack([first, second], axis=1)
    singular = np.linalg.svd(blocks @ frame, compute_uv=False)
    return np.array([sum(singular[:, 1]**2), sum(singular.sum(axis=1)**2) / 4])


def bell(t):
    return scores(v, u*np.cos(t) + w*np.sin(t))[1]


def exact(t):
    s = np.pi/4 + t
    return scores(v*np.cos(s) + u*np.sin(s), (w+z)/np.sqrt(2))[0]


def jump(f, h):
    return (f(h) + f(-h) - 2*f(0)) / h


assert np.allclose(scores(v, u), [0, 0.5], atol=1e-12, rtol=0)
for f, target in [(bell, 1), (exact, -2)]:
    value = jump(f, 1e-5)
    assert abs(value - target) < 1e-8
    print(f"{f.__name__} derivative jump {value:.6f}")
